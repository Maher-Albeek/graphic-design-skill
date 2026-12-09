# Formats — exact canvas sizes

Design at the **exact pixel (or mm) size** of the final medium. Fixed canvas, no
responsive layout. Screen formats render at 1× CSS px; export at `--scale 2` for
crisp delivery. Print formats render to PDF at the physical size with bleed.

## Screen / social (px, design at 1×, export @2×)

| Deliverable | Canvas (px) | Ratio | Notes |
|---|---|---|---|
| Instagram post (portrait) | **1080 × 1350** | 4:5 | The default IG feed post. Best reach. |
| Instagram post (square) | 1080 × 1080 | 1:1 | Legacy square. |
| Instagram / TikTok / Reels / Story | **1080 × 1920** | 9:16 | Full-screen vertical. Keep text in the safe zone (below). |
| TikTok cover | 1080 × 1920 | 9:16 | Vertical; the visible cover thumbnail is center-ish — keep the title clear of top/bottom UI. |
| YouTube thumbnail | **1280 × 720** | 16:9 | Big legible title, high contrast, readable at tiny size. |
| YouTube banner (safe area) | 2560 × 1440 (safe: 1546 × 423 centered) | 16:9 | Only the central safe area shows on all devices. |
| Facebook post | 1200 × 1500 | 4:5 | Or 1080×1350. |
| Facebook / LinkedIn link image | 1200 × 630 | 1.91:1 | Open-graph share image. |
| LinkedIn post (portrait) | 1080 × 1350 | 4:5 | |
| X / Twitter post image | 1600 × 900 | 16:9 | |
| Pinterest pin | 1000 × 1500 | 2:3 | |
| Open Graph / social share | 1200 × 630 | 1.91:1 | Website share card. |

### Vertical video "safe zone" (1080×1920)
UI chrome covers the edges. Keep essential text/logo inside:
- Top safe inset: **~220 px** (clock, "Following/For You").
- Bottom safe inset: **~320 px** (caption, buttons).
- Right safe inset: **~120 px** (like/comment/share rail).
Center your title roughly in the **middle 1080 × 1380** band.

## Print (design in mm → render to PDF at 300 dpi with bleed)

Standard bleed is **3 mm** on every edge; keep critical content ≥ **5 mm** inside
the trim (safe margin). `render.py --size A4 --bleed 3` sets the PDF page to
trim + 2×bleed.

| Deliverable | Trim size | With 3mm bleed | px @300dpi (trim) |
|---|---|---|---|
| A3 poster | 297 × 420 mm | 303 × 426 mm | 3508 × 4961 |
| A4 flyer/poster | 210 × 297 mm | 216 × 303 mm | 2480 × 3508 |
| A5 flyer | 148 × 210 mm | 154 × 216 mm | 1748 × 2480 |
| A6 postcard | 105 × 148 mm | 111 × 154 mm | 1240 × 1748 |
| DL flyer | 99 × 210 mm | 105 × 216 mm | 1169 × 2480 |
| **Business card (EU/intl)** | **85 × 55 mm** | 91 × 61 mm | 1004 × 650 |
| Business card (US) | 89 × 51 mm | 95 × 57 mm | 1050 × 602 |
| Square flyer | 148 × 148 mm | 154 × 154 mm | 1748 × 1748 |

**mm → px at 300 dpi:** `px = mm / 25.4 × 300`.
If you build print layouts in HTML using px, use **300 dpi** math (e.g. A4 =
2480×3508 px) OR author in `mm` units and let `render.py --size` set the PDF page.

## Logo deliverables
A logo is a *system*, not one image. Produce and test:
- **Square lockup** — 1000 × 1000 px, logo centered with margin (for avatars,
  app icons, stamps).
- **Horizontal lockup** — e.g. 1600 × 500 px, mark + wordmark side by side (for
  headers, letterheads).
- **Stacked lockup** — mark above wordmark (for narrow spaces).
- **Monochrome** version — one ink on paper, and reversed (paper on ink) — the
  logo must survive with no color.
- **Clear space** — define minimum padding around the mark (e.g. = the height of
  the mark's main letter).
- **Favicon test** — render the mark at **32 × 32 px** and **16 × 16 px** and
  confirm it is still recognizable. If it dies at 16px, simplify the mark.

## Business card
- Two sides: front (logo-led) + back (details).
- 85 × 55 mm trim, 3 mm bleed, keep text ≥ 5 mm from trim.
- Body text ≥ 7 pt; name/role larger; don't crowd. Leave breathing room.
