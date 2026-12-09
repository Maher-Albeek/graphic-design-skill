# Banned defaults — the "AI look" and what to do instead

These are the patterns that make a design instantly readable as *machine
output*. They are banned as **reflex defaults**. (A few can be used if they are
a genuine, deliberate part of a chosen art direction — but then you must be able
to say *why* in one line. "It's the default" is never a why.)

For each: **the tell**, and **the fix**.

---

### 1. Purple / blue / indigo gradients
**Tell:** `linear-gradient(135deg, #6a11cb, #2575fc)`, violet→blue, "SaaS hero."
**Fix:** Pick a palette from a real-world source — a risograph ink set, a film
poster, a fruit crate label, a Pantone print spec. One dominant color + one
accent. If you want depth, use overprint/multiply of two flat inks, not a smooth
spectrum sweep.

### 2. Gradient text (`background-clip: text`)
**Tell:** rainbow or violet→pink headline text.
**Fix:** Solid ink color. If the type needs energy, get it from **size, weight,
and a real typeface**, not a gradient fill. A single spot color on a contrasting
ground beats any gradient.

### 3. Glassmorphism / `backdrop-filter: blur()`
**Tell:** frosted translucent cards floating over a blurred background.
**Fix:** Opaque panels with a real edge (a hard rule, an overprint, a paper
texture). Let layers be solid and have weight.

### 4. Soft drop shadows on everything
**Tell:** `box-shadow: 0 10px 30px rgba(0,0,0,.1)` on every card.
**Fix:** Mostly **no** shadow. If you need separation, use a hard offset shadow
(a flat color block offset by a few px, Memphis/brutalist style), a keyline
rule, or just color contrast and whitespace.

### 5. Rounded cards, 12–24px radius, everywhere
**Tell:** every box has `border-radius: 16px`; the whole layout is a grid of
identical pills.
**Fix:** Default to **sharp corners (`0`)**. Use radius only where it means
something (a photo mask, a sticker, a token). If you round, commit — tiny 2–4px
or a full circle/stadium — never the mushy 16px middle.

### 6. Inter / Roboto / Poppins / Montserrat (Latin defaults)
**Tell:** the four fonts every AI picks.
**Fix:** Choose type for the direction. Good non-default Latin faces:
*Space Grotesk, Archivo / Archivo Expanded, Fraunces, Libre Franklin, Instrument
Serif, Bricolage Grotesque, Syne, Unbounded, DM Serif Display, Spectral, Zodiak,
Redaction, Public Sans, Newsreader* — and the grotesques/serifs listed per
direction in `directions.md`. Pair a display face with a plain text face.

### 7. Cairo / Tajawal as the default Arabic
**Tell:** every Arabic design uses Cairo or Tajawal — the Arabic equivalent of
Inter.
**Fix:** Match the direction. See `arabic-typography.md`: Reem Kufi, Aref Ruqaa,
Amiri, Rakkas, Lalezar, Marhey, Blaka, Kufam, Alexandria, El Messiri, Jomhuria,
Katibeh, Noto Kufi Arabic, IBM Plex Sans Arabic. Cairo/Tajawal are not *forbidden*,
but never the reflex pick.

### 8. Emoji used as icons 🚀📈✨
**Tell:** 🚀 for launch, 📈 for growth, 💡 for ideas, ✅ in bullet lists.
**Fix:** Use real vector marks (inline SVG), a typographic bullet (■ ▸ —), a
numeral, or nothing. Emoji as UI icons is the single loudest AI tell.

### 9. Generic thin line icons
**Tell:** 1.5px stroke, rounded-cap, Heroicons/Feather look, all identical weight.
**Fix:** If the design needs marks, draw them to match the type weight and the
direction (chunky geometric for Bauhaus, woodcut for vintage, none for Swiss).

### 10. Everything centered and symmetric
**Tell:** title centered, subtitle centered, button centered, all stacked mid-page.
**Fix:** Use an **asymmetric grid**. Anchor to a corner or an edge, use a strong
margin, let one element dominate and others sit off-axis. Symmetry is a choice
for specific directions (classical, some Swiss), not a fallback.

### 11. Equal-size elements, no hierarchy
**Tell:** headline, subhead, and body all within 1.5× of each other.
**Fix:** Brutal scale contrast. Headline **5–10×** the body size. One thing is
clearly the hero; everything else is support. See `composition.md`.

### 12. "Glowing orbs" / blurred gradient blobs
**Tell:** soft blurred colored circles floating in the background.
**Fix:** Delete them. Use real structure — a grid, a bold shape, a photo, a
pattern, flat color fields, type as the hero.

### 13. Dark navy + single neon accent ("tech startup")
**Tell:** `#0a0e27` background, one electric cyan/green highlight, glow.
**Fix:** If dark is right, use a *warm* or *off* dark (ink brown, deep green,
near-black warm gray) and a non-neon accent. Better yet, use the direction's
real palette.

### 14. Pill / stadium buttons with gradient fill
**Tell:** fully-rounded gradient CTA button.
**Fix:** A graphic (poster/flyer/social) rarely needs a UI "button" at all — a
CTA is set as type. If a button-like element helps, make it a flat rectangle or
a hand-drawn/stamped shape that fits the direction.

### 15. Sparkles ✨ / "magic AI" motifs
**Tell:** sparkle emoji or little four-point star glints on a "smart" product.
**Fix:** Remove. They signal "AI made this." Let the idea carry the magic.

### 16. Generic stock "tech" vibe
**Tell:** abstract 3D blobs, isometric gradients, circuit-board lines, hero with
a floating device mockup and a radial glow.
**Fix:** Ground the design in its actual subject with a real, specific visual
idea. Concrete beats abstract-tech every time.

---

## The one-line test
Before shipping, ask: *"If I saw this with no context, would I guess a machine
generated it?"* If yes → change the direction, the type, or the composition
until the answer is **no**.
