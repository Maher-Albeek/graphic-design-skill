#!/usr/bin/env python3
"""
slop_check.py — lint an HTML/CSS design for the "AI look" banned defaults.

Flags purple/blue SaaS gradients, gradient text, glassmorphism, soft drop
shadows, mushy border-radius used everywhere, backdrop-filter, blurred "orb"
blobs, emoji used as icons, banned default fonts, and letter-spacing applied to
Arabic text. For each hit it prints the offending snippet and the fix.

Usage:
  python3 slop_check.py design.html [more.html ...]

Exit code: 0 if clean, 1 if any banned pattern is found.
"""
import colorsys
import pathlib
import re
import sys

BANNED_FONTS = ["Inter", "Roboto", "Poppins", "Montserrat", "Cairo", "Tajawal",
                "Open Sans", "Lato", "Nunito"]
# Families that render Arabic — letter-spacing on these breaks the joins.
ARABIC_FONTS = ["reem kufi", "kufam", "noto kufi", "aref ruqaa", "amiri", "rakkas",
                "jomhuria", "katibeh", "lalezar", "marhey", "blaka", "alexandria",
                "readex", "ibm plex sans arabic", "el messiri", "lemonada", "cairo",
                "tajawal", "noto naskh", "scheherazade", "noto sans arabic", "changa",
                "almarai", "markazi", "harmattan", "mada", "baloo bhaijaan"]
# Latin-only families: letter-spacing with one of these is safe even in an Arabic doc.
LATIN_ONLY = ["space grotesk", "space mono", "fraunces", "newsreader", "archivo",
              "libre franklin", "instrument serif", "bricolage", "syne", "unbounded",
              "dm serif", "spectral", "public sans", "zodiak", "redaction", "monospace",
              "courier", "inter", "roboto", "poppins", "montserrat", "helvetica", "arial"]
PURPLE_NAMED = ["purple", "indigo", "violet", "blueviolet", "mediumpurple",
                "rebeccapurple", "slateblue", "darkviolet", "mediumslateblue"]

# Emoji / pictographic ranges (common "icon" emoji). Excludes plain punctuation.
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF"
    "\U00002190-\U000021FF\U00002B00-\U00002BFF\U0000FE00-\U0000FE0F\U00002700-\U000027BF]"
)
ARABIC_RE = re.compile("[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]")

HITS = []


def hit(sev, label, snippet, fix):
    HITS.append((sev, label, snippet.strip()[:160], fix))


def hex_to_hsl(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return None
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return (hh * 360, ss, ll)


def is_purpleblue(color):
    """True if a hex color is a saturated blue/indigo/violet/purple."""
    hsl = hex_to_hsl(color)
    if not hsl:
        return False
    hue, sat, light = hsl
    return 215 <= hue <= 300 and sat >= 0.30 and 0.15 <= light <= 0.80


def check(text):
    low = text.lower()

    # 1. Banned default fonts
    for f in BANNED_FONTS:
        if re.search(r"['\"\s:]%s(['\",;]|\s*[,;)])" % re.escape(f), text, re.I) \
           or re.search(r"family=%s" % re.escape(f.replace(" ", "+")), text, re.I):
            hit("ERR", f"banned default font: {f}",
                f, f"Swap {f} for a direction-appropriate face "
                   "(see references/directions.md & arabic-typography.md). "
                   "Inter/Roboto/Poppins/Montserrat and Cairo/Tajawal are the AI reflex.")

    # 2. Gradients containing purple/blue -> SaaS cliche
    for m in re.finditer(r"(linear|radial|conic)-gradient\s*\([^;{}]*\)", low):
        g = m.group(0)
        hexes = re.findall(r"#[0-9a-f]{3,8}", g)
        if any(is_purpleblue(h) for h in hexes) or any(n in g for n in PURPLE_NAMED):
            hit("ERR", "purple/blue gradient",
                g, "Drop the violet->blue gradient (the #1 AI tell). Use flat ink "
                   "from a real palette; for depth overprint two flats with "
                   "mix-blend-mode:multiply instead of a smooth sweep.")

    # 3. Gradient text
    if re.search(r"(-webkit-)?background-clip\s*:\s*text", low) or "text-fill-color" in low:
        hit("ERR", "gradient / clipped text",
            "background-clip:text", "No gradient text. Use a solid ink color; get "
            "energy from size, weight and a real typeface.")

    # 4. Glassmorphism
    for m in re.finditer(r"backdrop-filter\s*:[^;{}]+", low):
        hit("ERR", "glassmorphism (backdrop-filter)",
            m.group(0), "Remove frosted glass. Use opaque panels with a real edge "
            "(hard rule, overprint, paper texture).")

    # 5. Soft drop shadows (blurred, low-alpha). Hard offset shadows (blur 0) are OK.
    for m in re.finditer(r"box-shadow\s*:\s*([^;{}]+)", low):
        val = m.group(1)
        if "inset" in val:
            continue
        # Isolate the geometry: strip color functions, hex, var() and keywords,
        # so a hard shadow written "16px 16px 0 #000" reads blur=0 (unitless 0).
        alpha_m = re.search(r"rgba?\([^)]*,\s*(0?\.\d+|0|1)\s*\)", val)
        geom = re.sub(r"(rgba?|hsla?|var)\([^)]*\)", " ", val)
        geom = re.sub(r"#[0-9a-f]{3,8}", " ", geom)
        lengths = re.findall(r"-?\d*\.?\d+", geom)   # offset-x offset-y [blur] [spread]
        blur = float(lengths[2]) if len(lengths) >= 3 else 0.0
        soft = blur >= 4 and (alpha_m is None or float(alpha_m.group(1)) <= 0.6)
        if soft:
            hit("ERR", "soft drop shadow",
                m.group(0), "Lose the soft shadow on everything. Prefer no shadow, "
                "or a HARD offset shadow (e.g. 8px 8px 0 #000), a keyline, or color "
                "contrast for separation.")

    # 6. Blurred blobs / glowing orbs
    for m in re.finditer(r"filter\s*:\s*[^;{}]*blur\(\s*(\d+)", low):
        if int(m.group(1)) >= 20:
            hit("ERR", "blurred 'orb' blob",
                m.group(0), "Delete glowing/blurred blobs. Use real structure: grid, "
                "bold shape, photo, pattern, or type as hero.")

    # 7. Mushy border-radius used widely (8<r<=40 px)
    radii = []
    for m in re.finditer(r"border-radius\s*:\s*([^;{}]+)", low):
        for num in re.findall(r"(\d*\.?\d+)px", m.group(1)):
            if 8 < float(num) <= 40:
                radii.append(num + "px")
    if len(radii) >= 3:
        hit("ERR", "mushy rounded corners everywhere",
            ", ".join(radii[:6]), "Default to sharp corners (0). Round only with "
            "intent: tiny 2-4px, or a full circle/stadium. Avoid the 12-24px middle "
            f"on every box ({len(radii)} elements here).")

    # 8. Emoji used as icons (in rendered text, not in comments/attributes-ish)
    text_only = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text_only = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", text_only, flags=re.S | re.I)
    body_text = re.sub(r"<[^>]+>", "", text_only)
    emojis = set(EMOJI_RE.findall(body_text))
    if emojis:
        hit("ERR", "emoji used as icon/content",
            " ".join(list(emojis)[:12]), "Replace emoji with real vector marks "
            "(inline SVG), a typographic bullet (- / . / >), a numeral, or nothing. "
            "Emoji-as-icon is the loudest AI tell.")

    # 9. letter-spacing on Arabic (breaks letter joining).
    # letter-spacing is only harmful when it lands on Arabic text. Flag a rule when
    # it sets an Arabic font (definitely Arabic) or is ambiguous (no evidence it is
    # Latin). Treat as safe: a Latin-scoped selector, direction:ltr, a Latin-only
    # font, or text-transform:uppercase (Arabic has no case).
    if ARABIC_RE.search(text):
        for m in re.finditer(r"([^{}]*)\{([^}]*?letter-spacing\s*:\s*([^;}]+)[^}]*)\}", text):
            selector = m.group(1).strip()
            body, val = m.group(2), m.group(3).strip().lower()
            if val in ("0", "0px", "normal") or val.startswith("-"):
                continue
            bl = body.lower()
            arabic_font = any(f in bl for f in ARABIC_FONTS)
            if not arabic_font:
                if re.search(r"ltr|latin|\.en\b|\.lt\b|lang=[\"']?en", selector, re.I):
                    continue
                if re.search(r"direction\s*:\s*ltr", bl) or "uppercase" in bl:
                    continue
                if any(f in bl for f in LATIN_ONLY):
                    continue
            note = "this rule uses an Arabic font" if arabic_font else \
                   "no evidence this run is Latin — scope it or name a Latin font"
            hit("ERR", "letter-spacing on Arabic text",
                (selector + " { ... letter-spacing:" + val + " }  (" + note + ")"),
                "NEVER letter-space Arabic — it breaks the letter joins. Remove it, or "
                "scope letter-spacing to a [dir=ltr]/.latin/.lt run (or a Latin font).")

    # 10. Dark-navy + neon tech cliche (soft check)
    if re.search(r"#0[0-9a-f]1[0-9a-f]", low) and ("neon" in low or "glow" in low):
        hit("WARN", "possible navy+neon 'tech' cliche",
            "dark navy + glow", "If dark is right, use a warm/off dark and a "
            "non-neon accent, or the direction's real palette.")


def main():
    files = sys.argv[1:]
    if not files:
        sys.exit("usage: python3 slop_check.py design.html [more.html ...]")
    for f in files:
        p = pathlib.Path(f)
        if not p.exists():
            print(f"! not found: {f}", file=sys.stderr)
            continue
        HITS.clear()
        check(p.read_text(encoding="utf-8", errors="replace"))
        print(f"\n=== {f} ===")
        if not HITS:
            print("  clean — no banned 'AI look' patterns found.")
            continue
        errs = [h for h in HITS if h[0] == "ERR"]
        for sev, label, snip, fix in HITS:
            mark = "x" if sev == "ERR" else "~"
            print(f"  [{mark}] {label}")
            print(f"        found: {snip}")
            print(f"        fix:   {fix}")
        if errs:
            print(f"\n  {len(errs)} banned pattern(s) to fix.")
            globals()["_FAIL"] = True

    sys.exit(1 if globals().get("_FAIL") else 0)


if __name__ == "__main__":
    main()
