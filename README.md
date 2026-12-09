<!-- Bilingual README — English first, العربية below. -->

# graphic-designer — a Claude skill

**Design any graphic that looks like a human art director made it — not like typical AI output.**

A [Claude](https://claude.com/claude-code) skill for social posts, TikTok/Reels/Story covers, YouTube thumbnails, posters, flyers, invitations, business cards, logos and full brand identities — in **Arabic, English, or both**. It renders real **PNG/PDF at exact canvas sizes** from HTML/CSS, and lints every design against a banned-defaults checklist so it never drifts into the "AI look."

> The whole point: avoid the machine tells (purple gradients, glassmorphism, Inter everywhere, centered symmetry, emoji-as-icons, soft shadows on everything) and instead commit to **one deliberate art direction**, executed with real typographic craft.

---

## Before / after

Same event, two approaches. Left: the generic AI default. Right: this skill (a committed **risograph 2-colour** direction).

| ❌ Before — the "AI look" | ✅ After — graphic-designer |
|---|---|
| <img src="examples/00-before-after/before-ai-slop.png" width="360"> | <img src="examples/00-before-after/after-pressplay.png" width="360"> |
| purple→blue gradient · gradient text · glassmorphism card · Inter · centered & symmetric · emoji icons · glowing blobs · pill button · ✨ | two spot inks overprinted · misregistered headline · halftone & grain · Bricolage Grotesque + Fraunces · asymmetric · real hierarchy |

The "before" fails `slop_check.py` with **9** banned patterns; the "after" passes clean.

---

## What's inside

```
graphic-design-skill/
├── SKILL.md                     # the skill: frontmatter + the 6-step workflow
├── references/
│   ├── banned-defaults.md       # the "AI look" to avoid, with the fix for each
│   ├── directions.md            # 13 concrete art directions (palette/type/grid/moves)
│   ├── arabic-typography.md     # non-overused Arabic fonts + RTL rules + numerals
│   ├── formats.md               # exact px/mm sizes, bleed, logo & favicon specs
│   └── composition.md           # scale contrast, asymmetry, colour, texture
├── resources/
│   ├── resources.json           # ← the resource index: fonts (name+weights+script),
│   │                            #   palettes (hex per direction), formats, logo specs
│   ├── resources-board.html     # the same as a visual board (generated from the JSON)
│   └── resources-board.png      # rendered board — swatches + type specimens + logo sizing
├── scripts/
│   ├── render.py                # HTML → PNG (--scale 2) or PDF (--size A4 --bleed 3)
│   ├── slop_check.py            # lints HTML/CSS for the banned "AI look" patterns
│   ├── fetch_fonts.sh           # downloads fonts locally (@fontsource) for offline render
│   └── build_resources_board.py # regenerates the resources board from resources.json
├── templates/base.html          # fixed-canvas, RTL-ready skeleton + grain overlay
├── fonts/                        # local woff2 + fonts.css (so renders are deterministic)
└── examples/                     # 4 complete, rendered designs — each a different direction
```

### The workflow (SKILL.md)
1. **Read the brief** → purpose, audience, format, language.
2. **Pick ONE art direction** from `references/directions.md` that fits — never default to "modern clean minimal." Say the choice + why in one line.
3. **Write HTML/CSS** at the exact fixed canvas size (no responsive layout).
4. **Render** to PNG/PDF with `scripts/render.py`.
5. **Lint** with `scripts/slop_check.py` and fix every hit.
6. **Look at the PNG**, critique against the checklist, iterate at least once.

---

## Install

**As a Claude Code skill** (clone into your skills folder):
```bash
git clone https://github.com/Maher-Albeek/graphic-design-skill.git ~/.claude/skills/graphic-designer
```
Claude Code discovers it automatically; it triggers on any graphic/poster/logo/social-post request. You can also upload the packaged `graphic-designer.skill` in the Claude app.

**Set up rendering** (once):
```bash
pip install playwright && python3 -m playwright install chromium   # or reuse an existing Chromium
bash scripts/fetch_fonts.sh                                          # local fonts for offline render
```
> On a machine that already ships Chromium, point the renderer at it with
> `--chromium /path/to/chrome` or `export CHROMIUM_PATH=/path/to/chrome`.

---

## Usage

Just ask Claude for the graphic. For example:
- *"Design an Arabic TikTok cover for my tech channel MyLab."*
- *"Make a bilingual wedding photography flyer, A5, print-ready PDF."*
- *"I need a logo and business card for MAIM — photography & IT."*
- *"Instagram post announcing a listening party, English."*

Under the hood each run is:
```bash
# render a social design at 2x
python3 scripts/render.py design.html out.png --scale 2
# render a print design to PDF (A4, 3mm bleed)
python3 scripts/render.py flyer.html out.pdf --size A4 --bleed 3
# a custom print size in mm
python3 scripts/render.py card.html card.pdf --size 85x55 --bleed 3
# lint before shipping
python3 scripts/slop_check.py design.html
```

---

## The four worked examples

Each uses a **different** art direction and passes `slop_check.py`.

| | Example | Direction | Format |
|---|---|---|---|
| 1 | **MyLab** — Arabic TikTok cover | Brutalist | 1080×1920 |
| 2 | **NOOR** — bilingual wedding flyer | Editorial magazine | A5 print PDF |
| 3 | **MAIM** — logo + business card | Swiss × geometric Kufi | brand board + 85×55 card |
| 4 | **PRESS PLAY** — event post (EN) | Risograph 2-colour | 1080×1350 |
| 5 | **ليلة طرب** — music-night poster (AR) | 70s Levantine cinema | 1080×1350 |

<p>
<img src="examples/01-mylab-tiktok/mylab-tiktok.png" width="165">
<img src="examples/02-wedding-flyer/noor-wedding-flyer.png" width="165">
<img src="examples/03-maim-brand/maim-brand-board.png" width="165">
<img src="examples/04-event-ig-post/pressplay-ig.png" width="165">
<img src="examples/05-tarab-poster/tarab-poster.png" width="165">
</p>

---

## The resource board

One place for every font, palette and size the skill uses — `resources/resources.json`
(machine-readable) and `resources/resources-board.png` (visual). It catalogs **29 local
fonts** (name · script · available weights), the **13 art-direction palettes** (exact
hex), all **formats** (screen px + print mm/bleed), and the **logo lockup & favicon
specs**. Regenerate the board after editing the JSON with
`python3 scripts/build_resources_board.py`.

<img src="resources/resources-board.png" width="640">

---

## Arabic typography — done right
- Fonts beyond the overused Cairo/Tajawal: Reem Kufi, Aref Ruqaa, Amiri, Rakkas, Lalezar, Marhey, Noto Kufi Arabic, Alexandria, Readex Pro, El Messiri and more — with guidance on when to use each.
- **Never** `letter-spacing` on Arabic (it breaks the letter joins — the linter enforces this).
- RTL via `dir="rtl"` + logical CSS properties, taller line-height, intentional Arabic vs Latin numerals, and optically matched bilingual lockups.

---
---

<div dir="rtl" lang="ar">

# graphic-designer — سكِل لـ Claude

**صمِّم أي عمل جرافيكي يبدو وكأن مدير فني بشري صنعه — لا كأنه ناتج ذكاء اصطناعي نمطي.**

سكِل لـ [Claude](https://claude.com/claude-code) لتصميم منشورات السوشال ميديا، أغلفة تيك توك/ريلز/ستوري، صور يوتيوب المصغّرة، البوسترات، الفلايرات، الدعوات، كروت العمل، الشعارات والهويات البصرية الكاملة — بالعربية أو الإنجليزية أو كليهما. ينتج ملفات **PNG/PDF حقيقية بمقاسات دقيقة** من HTML/CSS، ويفحص كل تصميم مقابل قائمة ممنوعات حتى لا ينزلق إلى «شكل الذكاء الاصطناعي».

> الفكرة الأساسية: تجنُّب العلامات الآلية (التدرّجات البنفسجية، الزجاجية/glassmorphism، خط Inter في كل مكان، التناظر والتوسيط، الإيموجي كأيقونات، الظلال الناعمة على كل عنصر) والالتزام بدلاً من ذلك بـ**اتجاه فني واحد واعٍ**، مُنفَّذ بحرفية طباعية حقيقية.

### المكوّنات
- **SKILL.md** — السكِل نفسه: سير عمل من ٦ خطوات (اقرأ البريف ← اختر اتجاهًا فنيًا واحدًا ← اكتب HTML/CSS بالمقاس الدقيق ← صيّر ← افحص بـ slop_check ← انظر إلى الصورة وراجع).
- **references/** — ممنوعات «شكل الـ AI»، ١٣ اتجاهًا فنيًا، دليل الخطوط العربية وقواعد RTL، المقاسات الدقيقة، وقواعد التكوين.
- **scripts/** — `render.py` (تصيير PNG/PDF)، `slop_check.py` (فحص الممنوعات)، `fetch_fonts.sh` (تنزيل الخطوط محليًا).
- **examples/** — ٤ تصاميم مُصيَّرة فعليًا، كلٌّ باتجاه فني مختلف.

### التثبيت
```bash
git clone https://github.com/Maher-Albeek/graphic-design-skill.git ~/.claude/skills/graphic-designer
```
أو ارفع ملف `graphic-designer.skill` داخل تطبيق Claude.

### قاعدة الخط العربي الذهبية
- خطوط خارج المألوف (غير Cairo/Tajawal): Reem Kufi، Aref Ruqaa، Amiri، Rakkas، Marhey، Noto Kufi Arabic وغيرها.
- **ممنوع** استخدام `letter-spacing` مع النص العربي لأنه يكسر اتصال الحروف — والـ linter يرفضه تلقائيًا.
- اتجاه من اليمين لليسار عبر `dir="rtl"` والخصائص المنطقية، وارتفاع سطر أكبر، واختيار واعٍ بين الأرقام العربية واللاتينية.

</div>

---

<sub>Fonts are from Google Fonts via <a href="https://fontsource.org">@fontsource</a> (SIL Open Font License). Example brands (MyLab, NOOR, MAIM, PRESS PLAY) are fictional, for demonstration.</sub>
