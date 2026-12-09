# Art directions

Pick **ONE** per design. Each entry gives a palette (hex), a type pairing
(Latin + Arabic), the grid, signature moves, and what to avoid. Fonts named here
are all free (Google Fonts / @fontsource) — see `fetch_fonts.sh`.

When you choose, say it in one line: the direction + why it fits the brief.

---

## 1. Swiss International (International Typographic Style)
Objective, grid-driven, type-as-image. For the confident, the institutional, the
editorial.
- **Palette:** paper `#F4F1EA` or white `#FFFFFF`, ink `#111111`, one signal red
  `#E3140A` (or a single bold accent). Two colors + ground.
- **Type:** Latin *Archivo / Libre Franklin / Space Grotesk*; Arabic
  *IBM Plex Sans Arabic* or *Readex Pro*.
- **Grid:** strict 6- or 12-column, baseline grid, generous margins, flush-left
  ragged-right.
- **Signature:** huge flush-left headline, tiny meta set in a column, lots of
  active whitespace, a single thick rule, information as a table.
- **Avoid:** center alignment, decoration, more than one accent, shadows.

## 2. Brutalist / Neo-brutalist
Raw, loud, structural. For music, counterculture, bold tech, youth.
- **Palette:** stark `#FFFFFF`/`#000000` + one shouting color (`#FF4D00`,
  `#2B00FF`, acid `#C6FF00`). High contrast only.
- **Type:** Latin *Archivo Expanded / Space Mono / Unbounded*; Arabic
  *Alexandria* (heavy) or *Noto Kufi Arabic* black.
- **Grid:** intentionally crude — big blocks, hard borders (`3–8px solid`),
  offset hard shadows (`8px 8px 0 #000`), overlapping boxes.
- **Signature:** monospace labels, visible borders, oversize type that overflows
  the frame, raw `<hr>` rules, zero rounded corners.
- **Avoid:** soft shadows, gradients, politeness, breathing room for its own sake.

## 3. Risograph / 2-color print
Warm, tactile, hand-printed. Grain, overprint, slight misregistration. For
community, culture, zines, indie events.
- **Palette:** exactly **two inks** from a riso set, e.g. Fluoro Pink `#FF48B0`
  + Blue `#0078BF`; or Yellow `#FFD800` + Black; overprint where they overlap
  (`mix-blend-mode: multiply`).
- **Type:** Latin *Bricolage Grotesque / Fraunces*; Arabic *Marhey* or
  *El Messiri*.
- **Grid:** loose, poster-like, one big image/shape + display type.
- **Signature:** heavy grain overlay, halftone dots, 1–2px channel misregistration
  (offset the two inks), paper-white gaps, flat shapes.
- **Avoid:** more than 2–3 inks, smooth gradients, crisp digital perfection.

## 4. Bauhaus / Constructivist
Primary colors, pure geometry, diagonal energy. For design-forward, cultural,
architectural, educational.
- **Palette:** red `#E53922`, blue `#2456A6`, yellow `#F2C14E`, black, paper.
- **Type:** Latin *Archivo / Syne*; Arabic *Reem Kufi* (geometric Kufi pairs
  perfectly with Bauhaus geometry).
- **Grid:** geometric blocks, circles, triangles; strong diagonal axis (15–45°).
- **Signature:** primary-color shapes as composition, type set on an angle or
  along a shape, bold circle/triangle/square motifs, flat fills.
- **Avoid:** photos, gradients, pastel, timidity.

## 5. Editorial magazine
Sophisticated, contrast of a big serif display with a clean sans. For fashion,
lifestyle, long-read, premium.
- **Palette:** warm off-white `#F6F2EC`, ink `#1A1A1A`, one refined accent
  (`#9B2D1F` oxblood, or `#1E3A2F` forest). Restrained.
- **Type:** Latin display *Fraunces / Instrument Serif / DM Serif Display* + text
  *Newsreader / Spectral*; Arabic *Aref Ruqaa* (display) + *Amiri* (text).
- **Grid:** multi-column, drop caps, pull quotes, hanging folios, fine hairline
  rules, big image well.
- **Signature:** dramatic serif headline, elegant leading, kicker/standfirst,
  real typographic hierarchy, italic for emphasis.
- **Avoid:** sans-only, cramped margins, centered everything.

## 6. 70s Levantine / Syrian & Egyptian cinema poster
Hand-painted feel, hot saturated color, dramatic display Arabic, retro Latin.
For film, music, nostalgia, culture, anything with heat and romance.
- **Palette:** sun-faded — mustard `#E6A817`, brick red `#C23B22`, teal `#1F6E6A`,
  cream `#F2E8CF`, warm black. Saturated but slightly aged.
- **Type:** Arabic display *Rakkas* or *Jomhuria* or *Katibeh* (tall dramatic);
  Latin *Fraunces* (opsz high) or a condensed grotesque.
- **Grid:** poster — big title top or bottom, central illustration/photo area,
  credits in a block.
- **Signature:** dramatic oversized Arabic title, halftone or grain on imagery,
  warm vignette, hand-lettered energy, starburst/banner shapes used sparingly.
- **Avoid:** cool blues, clean minimalism, thin type, pastel.

## 7. Arabic calligraphic modernism (Kufi geometry)
Contemporary design built on the geometry of square/geometric Kufi. For brand,
cultural institutions, premium Arabic-first work.
- **Palette:** ink + paper + one metal or jewel tone (`#B38A3F` brass,
  `#0E3B2E` deep green, `#6E1423` deep red).
- **Type:** Arabic *Reem Kufi* or *Kufam* or *Noto Kufi Arabic* as the hero; tiny
  Latin support in *Space Grotesk*.
- **Grid:** modular square grid; the Arabic letterforms *are* the composition.
- **Signature:** a word built as a geometric unit, interlocking square Kufi,
  negative-space play, restrained palette, the type as logo.
- **Avoid:** letter-spacing (breaks joining), busy backgrounds, Latin dominance.

## 8. Zine / collage / cut-and-paste
Photocopied, torn-paper, DIY, punk. For youth, music, activism, raw energy.
- **Palette:** black + photocopy gray + one highlighter (`#F7F733`, `#FF2E63`),
  paper white.
- **Type:** mixed on purpose — *Space Mono*, ransom-note mixing, *Archivo Black*,
  Arabic *Lalezar* or *Blaka* for a loud cut-out look.
- **Grid:** none — rotated elements, torn edges, tape, overlapping scans, xerox
  grain.
- **Signature:** rotation (−6° to 8°), torn/ripped masks, halftone photos, hand
  scrawl, sticker shapes, high-contrast threshold images.
- **Avoid:** alignment, smoothness, corporate calm.

## 9. Photo-led cinematic
A strong photograph does the work; type is a quiet, confident overlay. For
events, travel, hospitality, portraits, weddings.
- **Palette:** driven by the photo + one neutral type color (white or near-black)
  + at most one accent. Color-grade the image (teal shadows / warm highlights,
  or a film LUT feel) rather than adding UI color.
- **Type:** Latin *Instrument Serif / Fraunces / Libre Franklin*; Arabic
  *El Messiri* or *Aref Ruqaa*.
- **Grid:** full-bleed image, type anchored to one edge or corner with a scrim or
  gradient-to-solid (a *subtle* dark-to-transparent, NOT a decorative gradient).
- **Signature:** cinematic crop, letterbox bars optional, film grain, restrained
  type, strong focal point in the photo.
- **Avoid:** covering the photo's focal point, rainbow overlays, centered text
  blocks dumped on busy areas.

## 10. Japanese minimal
Extreme restraint, asymmetry, enormous whitespace, tiny precise type, vertical
rhythm. For premium, calm, craft, wellness, architecture.
- **Palette:** paper `#FBFAF7`, sumi ink `#1B1B1B`, maybe one muted accent
  (`#9C3B2E` vermilion used *tiny*).
- **Type:** Latin *Zen Kaku / Libre Franklin* light; Arabic *Readex Pro* light.
- **Grid:** vast margins, one small cluster of type off-center, a single thin
  line or small mark, lots of empty space treated as the subject.
- **Signature:** 80%+ empty canvas, micro-type, one considered mark, perfect
  alignment to an unexpected axis.
- **Avoid:** filling space, big type everywhere, decoration, symmetry-by-default.

## 11. Acid / experimental type (Y2K / anti-design)
Warped, chromatic, loud, digital-native rebellion. For music, fashion drops,
Gen-Z, nightlife.
- **Palette:** chrome/silver `#C9CDD2`, acid green `#B6FF00`, hot magenta
  `#FF00A8`, black. Or a blown-out duotone.
- **Type:** Latin *Unbounded / Syne / Space Mono*; Arabic *Blaka* or *Lalezar*.
- **Grid:** broken — type on paths, stretched/condensed, overlapping, warped
  (CSS transforms, skew), repeated tiled words.
- **Signature:** extreme scale, chrome text, repetition, glitch offset, warped
  baselines, dense maximalism.
- **Avoid:** calm, grids, "tasteful," thin elegant serifs.

## 12. Memphis / 80s postmodern
Playful geometric shapes, squiggles, confetti, clashing pastels + brights. For
kids, fun events, retro, playful brands.
- **Palette:** mint `#4ECDC4`, coral `#FF6B6B`, yellow `#FFE66D`, black squiggle,
  lilac `#B388EB` (used as a *shape*, not a gradient), on white.
- **Type:** Latin *Bricolage Grotesque / Archivo* heavy; Arabic *Marhey* or
  *Lalezar*.
- **Grid:** scattered geometric confetti, hard shapes, zigzags, dotted/striped
  fills, 90s pattern blocks.
- **Signature:** squiggles, triangles, half-circles, polka-dot and stripe fills,
  playful off-grid placement, flat bold color.
- **Avoid:** gradients, realism, muted sophistication.

## 13. Vintage packaging / label
Crafted, trustworthy, heritage. Badges, borders, condensed type, muted print
palette. For food, coffee, spirits, apothecary, artisanal brands.
- **Palette:** kraft `#C8A96A`, deep cream `#EFE6D2`, bottle green `#2C4A3B`,
  oxblood `#6E2A2A`, ink. Muted, printed.
- **Type:** Latin condensed *Archivo (condensed)/Fraunces*; small caps; Arabic
  *Amiri* or *Aref Ruqaa* for heritage warmth.
- **Grid:** centered-but-crafted (one of the few places symmetry is right),
  framed by a border/badge, banner ribbons, established-date line.
- **Signature:** engraved/woodcut marks, ornamental border, "EST. 1998", small
  caps + tracking (Latin only), tiers of information in a seal.
- **Avoid:** neon, gradients, modern minimalism, letter-spacing on Arabic.

---

## Quick chooser
| Brief feels… | Try direction |
|---|---|
| Institutional, confident, editorial | Swiss (1), Editorial (5) |
| Loud, young, musical, bold | Brutalist (2), Zine (8), Acid (11) |
| Warm, human, community, indie | Risograph (3), Memphis (12) |
| Cultural, Arabic-first, premium brand | Kufi modernism (7), Editorial (5) |
| Nostalgic, filmic, romantic, heat | 70s cinema (6), Photo cinematic (9) |
| Calm, premium, craft, wellness | Japanese minimal (10), Vintage label (13) |
| Design-forward, geometric, educational | Bauhaus (4) |
| Photo is the star (wedding, event, travel) | Photo cinematic (9) |
