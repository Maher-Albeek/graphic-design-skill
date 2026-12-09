# Arabic typography

Arabic is not "Latin with a different font." It joins, it runs right-to-left, it
has its own rhythm. Most AI Arabic design fails in three ways: it uses Cairo or
Tajawal by reflex, it applies `letter-spacing` (which **breaks the joins** and
looks broken to any reader), and it uses cramped Latin line-heights. This file
fixes all three.

## Font palette — non-overused, free, and when to use each

All available via Google Fonts / `@fontsource` (see `fetch_fonts.sh`).

| Font | Character | Use for |
|---|---|---|
| **Reem Kufi** | geometric, modern Kufi, even | Brand, logos, Kufi modernism, Bauhaus pairing, headlines. Very clean and non-cliché. |
| **Kufam** | geometric Kufi with more warmth | Alternative to Reem Kufi, headings, brand. |
| **Noto Kufi Arabic** | neutral Kufi, many weights | Brutalist (black weight), UI-adjacent, bold display. |
| **Aref Ruqaa** | elegant Ruqʿah/Naskh display | Editorial display, vintage, heritage, luxury headlines. Has beautiful bold. |
| **Amiri** | classical Naskh, bookish | Body text, poetry, heritage, formal/religious, editorial text. The go-to for refined running Arabic. |
| **Rakkas** | tall, dramatic, display | 70s cinema posters, big expressive titles, one word hero. Display only. |
| **Jomhuria** | very heavy display, poster | Cinema/poster mega-titles, loud single words. Display only, huge sizes. |
| **Katibeh** | thin elegant display | Dramatic thin titles, cinematic, poetic headers. Display only. |
| **Lalezar** | friendly bold display, rounded | Zine, playful, youth, Memphis, loud casual titles. |
| **Marhey** | playful, slightly quirky | Fun events, kids, risograph, community, friendly brands. |
| **Blaka** | bold display with outline variants | Acid/experimental, zine, loud graphic titles. |
| **Alexandria** | clean geometric sans (Latin+Arabic) | Brutalist (heavy), modern bilingual UI/graphic, pairs with Latin grotesques. |
| **Readex Pro** | low-contrast humanist sans (Latin+Arabic) | Swiss, minimal, clean bilingual body + headings; great multi-weight. |
| **IBM Plex Sans Arabic** | corporate-humanist, precise | Swiss, editorial sans, clean institutional bilingual. |
| **El Messiri** | modern with calligraphic flavor | Photo-led, editorial, warm headings, bilingual. |
| **Lemonada** | rounded, soft, friendly | Soft brands, food, kids, casual warmth. |

**Never the reflex default:** Cairo, Tajawal. (Usable if *specifically* chosen,
but they are the Inter/Roboto of Arabic — avoid unless there's a real reason.)

### Pairing suggestions (display + text)
- Heritage/editorial: **Aref Ruqaa** (display) + **Amiri** (text)
- Modern brand: **Reem Kufi** (display) + **Readex Pro** (text)
- Clean bilingual: **IBM Plex Sans Arabic** throughout (weights do the work)
- Cinema poster: **Rakkas**/**Jomhuria** (title) + **Amiri** (credits)
- Playful: **Marhey** or **Lalezar** (display) + **Alexandria** (text)

## RTL rules — always

```html
<html lang="ar" dir="rtl">
```
Set `dir="rtl"` on the Arabic container. For a bilingual design, keep the root
in the dominant language's direction and wrap the other-language runs:
```html
<p dir="rtl">النص العربي هنا</p>
<p dir="ltr">English line here</p>
```

Use **logical properties**, not physical ones, so layout mirrors correctly:
- `margin-inline-start` / `margin-inline-end` (not `margin-left`/`right`)
- `padding-inline-start` / `padding-inline-end`
- `inset-inline-start` / `text-align: start` / `end`
- `border-inline-start`

## The golden rules

1. **NEVER `letter-spacing` on Arabic.** It inserts gaps between letters that
   must stay joined, producing broken, disconnected words. This is the #1 tell
   of a non-reader's Arabic design. (The `slop_check.py` linter flags it.)
   - If you need to loosen a Latin run, scope `letter-spacing` to the `[dir=ltr]`
     element only — never a shared rule that also hits Arabic.

2. **Taller line-height.** Arabic has tall ascenders, deep descenders, and marks
   above/below. Use `line-height: 1.6–2.0` for body (vs ~1.4 for Latin), and give
   display Arabic generous leading so dots/marks don't collide.

3. **Kashida for justification, not tracking.** Arabic is justified by stretching
   the connecting *kashida* (tatweel) baseline inside words — `text-align-last`
   and `text-justify` where supported — never by spacing letters apart. For
   display work, just set ragged and size it; don't force-justify.

4. **Numerals — choose deliberately.**
   - **Western/Latin digits** `0 1 2 3 4 5 6 7 8 9` (a.k.a. "Arabic numerals")
     are standard in most of the Arab world (Egypt, Levant, Maghreb in Latin
     contexts).
   - **Eastern Arabic-Indic digits** `٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩` read as more
     traditional / Gulf / formal.
   - Pick ONE and use it consistently. Control it with CSS when the font supports
     it: `font-feature-settings: "numr"`… or simply type the digits you want. For
     dates/phones in a bilingual piece, usually Latin digits read cleaner.

5. **Mixing Arabic + Latin — match optical size.** Arabic and Latin have
   different x-heights and visual weights at the same `font-size`. When they sit
   together (a bilingual lockup, a logo), **optically** match them:
   - Arabic often needs to be set ~5–15% larger than Latin to feel equal.
   - Align to a shared baseline or optical center, not just `font-size`.
   - Match weight/contrast — pair a bold Arabic with a bold Latin, a humanist
     Arabic with a humanist Latin (e.g. Readex Pro + Libre Franklin).

6. **Don't fake bold/italic.** Arabic has no italic. Use real weights of the
   family; never `font-style: italic` or synthetic `transform: skew` on Arabic.

7. **Diacritics (tashkīl).** Only include harakat if the brief needs them
   (Qur'anic, poetic, pedagogical). They add vertical space — increase
   line-height further. For most display work, leave them off.

## Quick CSS starter for Arabic text
```css
.ar {
  direction: rtl;
  font-family: "Readex Pro", system-ui, sans-serif;
  line-height: 1.8;
  letter-spacing: normal;        /* never a positive value */
  text-align: start;
  font-feature-settings: "liga" 1, "calt" 1;  /* keep contextual joins on */
}
```

## Rendering check
After rendering (step 6 of the workflow), **look** at the Arabic in the PNG:
- Are letters **connected** within each word? (If they're spaced apart → you have
  `letter-spacing` somewhere, or the wrong font didn't load.)
- Does it read **right-to-left** (first word on the right)?
- Do marks/dots have room, or are they clipped by a tight line-height?
- Did the intended Arabic font load, or did it fall back to a system font?
  (`render.py` fails loudly if a declared font is missing.)
