#!/usr/bin/env python3
"""
render.py — render a fixed-canvas HTML design to a crisp PNG or a print-ready PDF.

Uses Playwright (Chromium). Waits for document.fonts.ready AND force-loads every
@font-face declared in the page, FAILING LOUDLY if any declared font cannot load
(so a silent fallback to a system font can never slip through).

Usage:
  # Screen / social -> PNG. --scale 2 for 2x export.
  python3 render.py design.html out.png --scale 2
  # Screenshot a specific element instead of the viewport:
  python3 render.py design.html out.png --scale 2 --selector ".canvas"

  # Print -> PDF at a named size with bleed (mm). print-background always on.
  python3 render.py flyer.html out.pdf --size A4 --bleed 3
  python3 render.py card.html  out.pdf --size 85x55 --bleed 3   # custom WxH in mm

Options:
  --scale N        device pixel ratio for PNG export (default 1; use 2 for retina)
  --selector CSS   element to screenshot for PNG (default: .canvas if present, else full page)
  --size NAME|WxH  PDF only: A3 A4 A5 A6 DL or custom "WIDTHxHEIGHT" in mm
  --bleed MM       PDF only: bleed added to every edge (default 0)
  --chromium PATH  path to a chromium/chrome binary (else $CHROMIUM_PATH, else Playwright's)
  --no-font-check  skip the strict font-load check (not recommended)

Exit code is non-zero on any font failure or render error.
"""
import argparse
import os
import pathlib
import sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit(
        "playwright is not installed.\n"
        "  pip install playwright && python3 -m playwright install chromium\n"
        "Or point --chromium / $CHROMIUM_PATH at an existing Chromium binary."
    )

# Named trim sizes in mm (portrait).
SIZES_MM = {
    "A3": (297, 420), "A4": (210, 297), "A5": (148, 210), "A6": (105, 148),
    "DL": (99, 210), "LETTER": (216, 279), "BUSINESS": (85, 55), "BC": (85, 55),
}


def parse_size(spec):
    if spec is None:
        return None
    key = spec.upper()
    if key in SIZES_MM:
        return SIZES_MM[key]
    if "X" in key:
        w, h = key.split("X", 1)
        return (float(w), float(h))
    raise SystemExit(f"Unknown --size '{spec}'. Use a name {list(SIZES_MM)} or WxH in mm.")


# JS run in the page: force-load every @font-face family, report any that fail.
FONT_CHECK_JS = r"""
async () => {
  const families = new Set();
  for (const sheet of Array.from(document.styleSheets)) {
    let rules;
    try { rules = sheet.cssRules; } catch (e) { continue; }   // cross-origin
    if (!rules) continue;
    for (const rule of Array.from(rules)) {
      if (rule.constructor && rule.constructor.name === 'CSSFontFaceRule') {
        const fam = (rule.style.getPropertyValue('font-family') || '').trim()
          .replace(/^['"]|['"]$/g, '');
        if (fam) families.add(fam);
      }
    }
  }
  const failed = [];
  for (const fam of families) {
    try {
      await document.fonts.load(`bold 24px "${fam}"`);
      await document.fonts.load(`normal 24px "${fam}"`);
    } catch (e) { /* load() can reject; check() below is the real verdict */ }
    if (!document.fonts.check(`24px "${fam}"`)) failed.push(fam);
  }
  await document.fonts.ready;
  return { declared: Array.from(families), failed };
};
"""


def main():
    ap = argparse.ArgumentParser(description="Render fixed-canvas HTML to PNG or PDF.")
    ap.add_argument("input", help="input .html file")
    ap.add_argument("output", help="output .png or .pdf (format inferred from extension)")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--selector", default=None)
    ap.add_argument("--size", default=None)
    ap.add_argument("--bleed", type=float, default=0.0)
    ap.add_argument("--chromium", default=os.environ.get("CHROMIUM_PATH"))
    ap.add_argument("--no-font-check", action="store_true")
    args = ap.parse_args()

    in_path = pathlib.Path(args.input).resolve()
    if not in_path.exists():
        sys.exit(f"input not found: {in_path}")
    out_path = pathlib.Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    is_pdf = out_path.suffix.lower() == ".pdf"
    url = in_path.as_uri()

    launch_kwargs = {"args": ["--no-sandbox", "--headless=new"]}
    if args.chromium:
        launch_kwargs["executable_path"] = args.chromium

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        # PDF needs the 'screen' media emulated off by default (we want print bg);
        # device_scale_factor drives PNG crispness.
        context = browser.new_context(device_scale_factor=(1.0 if is_pdf else args.scale))
        page = context.new_page()
        page.goto(url, wait_until="networkidle")
        try:
            page.wait_for_function("document.fonts && document.fonts.status === 'loaded'", timeout=8000)
        except Exception:
            pass  # the strict check below is the authority

        if not args.no_font_check:
            result = page.evaluate(FONT_CHECK_JS)
            declared = result.get("declared", [])
            failed = result.get("failed", [])
            if declared:
                print(f"fonts declared: {', '.join(declared)}", file=sys.stderr)
            if failed:
                browser.close()
                sys.exit(
                    "FONT LOAD FAILURE — these @font-face families did not load and would "
                    f"fall back to a system font:\n  {', '.join(failed)}\n"
                    "Fix the @font-face src paths (run scripts/fetch_fonts.sh) and re-render. "
                    "Pass --no-font-check only if you truly intend a fallback."
                )

        if is_pdf:
            size = parse_size(args.size)
            if size is None:
                browser.close()
                sys.exit("--size is required for PDF output (e.g. --size A4 or --size 85x55).")
            w_mm, h_mm = size
            b = args.bleed
            page.emulate_media(media="print")
            page.pdf(
                path=str(out_path),
                width=f"{w_mm + 2 * b}mm",
                height=f"{h_mm + 2 * b}mm",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                prefer_css_page_size=False,
            )
        else:
            target = None
            if args.selector:
                target = page.query_selector(args.selector)
                if target is None:
                    browser.close()
                    sys.exit(f"selector not found: {args.selector}")
            elif page.query_selector(".canvas"):
                target = page.query_selector(".canvas")
            if target is not None:
                target.screenshot(path=str(out_path))
            else:
                page.screenshot(path=str(out_path), full_page=True)

        browser.close()
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
