# Composition — the craft that separates design from decoration

The art direction gives you a style. Composition is how you actually arrange it
so it reads, has a focal point, and feels intentional. Work these into every
design.

## 1. Scale contrast — the single biggest lever
AI output tends to size everything the same. Humans don't.
- The **headline** should be **5–10× the body** size. A hero word can fill a
  third to half the canvas.
- Establish a clear ladder: hero → sub → supporting → fine print. Each step a
  real jump (e.g. 160 / 48 / 24 / 14 px), not a timid 1.2× increment.
- One element dominates. Everything else is clearly secondary. If two things
  fight for attention, you have no focal point — shrink one.

## 2. Asymmetry and intentional grids
- Default to an **asymmetric** layout: anchor the hero to a corner or edge, run a
  strong column, let supporting elements sit off the center axis.
- Use a real grid (columns + baseline) and then **break it on purpose** for one
  element to create tension.
- Center-aligned, vertically-stacked, everything-mirrored is the AI default.
  Use true symmetry only when the direction calls for it (classical, some vintage
  labels, certain Swiss posters) — and then make it *rigorously* symmetric, not
  accidentally.
- Alignment is non-negotiable: flush edges, consistent margins, items sharing
  baselines/axes. Sloppy near-alignment reads as amateur even in a "messy"
  direction (zine messiness is *controlled*).

## 3. Whitespace is a material
- Empty space is not wasted — it's the frame that makes the subject loud.
- Give the hero room to breathe; don't fill every corner.
- Generous, *consistent* margins. Pick a margin unit and hold it.
- In minimal directions, the emptiness **is** the design (see Japanese minimal).

## 4. Typefaces — max two
- **Two typefaces maximum** per design (a display + a text), or one family used
  across weights. A third face is almost always a mistake.
- Let weight, size, case, and color create variety — not more fonts.
- Pair with contrast: a characterful display + a neutral workhorse. Don't pair
  two display faces or two similar grotesques.
- For bilingual, pick an Arabic and a Latin that share a temperament (both
  humanist, or both geometric) and optically match their sizes (see
  `arabic-typography.md`).

## 5. Color strategy
Choose from one of these disciplined models — never "a bit of everything":
- **1 dominant + 1 accent:** one color owns ~70–90% of the canvas, one accent
  does the pointing. Plus a neutral (paper/ink).
- **Strict 2–3 color print palette:** as in riso/screenprint — flat inks,
  overprint where they overlap (`mix-blend-mode: multiply`), no gradients.
- **Photo-driven:** let a color-graded image set the palette; type stays neutral
  (one ink) + at most one accent.
- Pull real hex from the chosen direction in `directions.md`. Test contrast —
  text must be legible (aim WCAG AA for body: ~4.5:1).
- Avoid: rainbow palettes, purple/blue SaaS gradients, navy+neon, muddy mixes.

## 6. Texture and craft — kill the sterile flat look
A perfectly flat vector surface is part of the AI tell. Add material where the
direction wants it, with CSS/SVG (no external images needed):

**Film / print grain** (overlay):
```css
.grain::after{
  content:""; position:absolute; inset:0; pointer-events:none;
  opacity:.12; mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml;utf8,\
<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'>\
<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/>\
<feColorMatrix type='saturate' values='0'/></filter>\
<rect width='100%' height='100%' filter='url(%23n)'/></svg>");
}
```

**Halftone dots** (duotone / riso / pop):
```css
.halftone{
  background-image:radial-gradient(circle, #000 1.2px, transparent 1.3px);
  background-size:8px 8px;
}
```

**Paper / toothy stock:** a subtle turbulence noise at low opacity over a warm
off-white ground reads as paper.

**Overprint / misregistration (riso):** stack two flat-colored copies of a shape,
offset one by 1–2px, `mix-blend-mode:multiply`.

Use texture with restraint — it should feel like a material, not a filter dumped
on top.

## 7. Hierarchy & reading path
- Decide the **order** a viewer reads: what grabs first, second, third. Design
  that path with size, color, and position.
- One clear entry point. Don't make the eye hunt.
- Fine print (date, handle, URL) is small and out of the way, but present and
  aligned.

## 8. Edges, bleed, safe area
- Print: art runs to the **bleed** (3mm past trim); keep text ≥5mm inside trim.
- Vertical video: keep title/logo inside the safe zone (see `formats.md`).
- Nothing important touches a raw edge unless it's a deliberate "bleed-off" move.

## Pre-flight (match the SKILL.md critique)
- [ ] One obvious focal point; 5–10× scale contrast headline→body.
- [ ] Asymmetric/intentional layout (or rigorous symmetry on purpose).
- [ ] ≤ 2 typefaces; weights carry the variety.
- [ ] Disciplined palette (1+1 accent, or strict print set, or photo-led).
- [ ] Texture/craft present where the direction wants it; not sterile flat.
- [ ] Consistent margins; everything aligned to something.
- [ ] Arabic: connected, RTL, no letter-spacing, roomy line-height.
- [ ] Passes `slop_check.py`; doesn't read as generic AI output.
