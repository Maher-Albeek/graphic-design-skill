#!/usr/bin/env python3
# Generates resources/resources-board.html from resources/resources.json
import json, pathlib, html

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "resources/resources.json").read_text(encoding="utf-8"))

def esc(s): return html.escape(str(s))

def text_on(hexc):
    h = hexc.lstrip("#")
    r,g,b = (int(h[i:i+2],16) for i in (0,2,4))
    lum = (0.299*r + 0.587*g + 0.114*b)/255
    return "#EFEAE0" if lum < 0.6 else "#15130d"

def pick_weight(ws, prefer):
    ws = sorted(ws)
    for p in prefer:
        if p in ws: return p
    return ws[-1] if ws else 400

# ---- palettes ----
pal_rows = []
for p in data["palettes"]:
    sw = "".join(
        f'<div class="sw" style="background:{c[1]};color:{text_on(c[1])}"><span class="hex">{esc(c[1])}</span>'
        f'<span class="cn">{esc(c[0])}</span></div>' for c in p["colors"])
    tp = "LAT " + " · ".join(p["type"]["latin"][:2]) + "  /  AR " + " · ".join(p["type"]["arabic"][:2])
    pal_rows.append(
        f'<div class="prow"><div class="pname"><b>{esc(p["direction"])}</b>'
        f'<span class="tp">{esc(tp)}</span></div><div class="swrow">{sw}</div></div>')

# ---- fonts ----
def font_cell(f, sample, rtl):
    w = pick_weight(f["weights"], [800,900,700,600,500,400])
    d = ' dir="rtl"' if rtl else ''
    wl = " ".join(str(x) for x in f["weights"])
    return (f'<div class="fcell"><div class="samp" style="font-family:\'{esc(f["name"])}\';'
            f'font-weight:{w}"{d}>{esc(sample)}</div>'
            f'<div class="fmeta"><span class="fn">{esc(f["name"])}</span>'
            f'<span class="fw">{esc(f["script"])} · wt {esc(wl)}</span></div>'
            f'<div class="fuse">{esc(f["use"])}</div></div>')

ar_cells = "".join(font_cell(f, "تصميم جرافيك", True) for f in data["fonts"]["arabic"])
lat_cells = "".join(font_cell(f, "Design Ag", False) for f in data["fonts"]["latin"])

# ---- logo specs ----
ls = data["logo_specs"]
lock = "".join(
    f'<div class="lk"><div class="lkbox">{esc(l.get("size_px", l.get("note","stacked")))}</div>'
    f'<div class="lkn">{esc(l["name"])}</div><div class="lku">{esc(l["use"])}</div></div>'
    for l in ls["lockups"])
fav = "".join(f'<div class="favb" style="width:{s}px;height:{s}px"></div><span class="favl">{s}px</span>'
              for s in ls["favicon_tests_px"])

# ---- formats tables ----
def table(title, rows, heads):
    h = "".join(f"<th>{esc(x)}</th>" for x in heads)
    r = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="ftab"><div class="ftt">{esc(title)}</div><table><tr>{h}</tr>{r}</table></div>'

fmt = data["formats"]
t1 = table("Screen (px)", fmt["screen_px"], ["Deliverable","Size","Ratio"])
t2 = table("Print (mm · trim / +3mm bleed)", fmt["print_mm_trim_bleed3"], ["Deliverable","Trim","Bleed"])

HTML = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<title>graphic-designer — design resources board</title>
<link rel="stylesheet" href="../fonts/fonts.css">
<style>
  *,*::before,*::after{{margin:0;padding:0;box-sizing:border-box;}}
  html,body{{background:#2b2b2b;}}
  :root{{--paper:#EFEAE0;--ink:#16140F;--accent:#C0491F;--soft:#726A5B;--line:rgba(22,20,15,.16);}}
  .canvas{{position:relative;width:1680px;overflow:hidden;background:var(--paper);color:var(--ink);
    font-family:"Space Grotesk",sans-serif;padding:70px 80px 80px;}}
  .cap{{font-family:"Space Mono",monospace;font-size:16px;letter-spacing:.2em;text-transform:uppercase;
    color:var(--soft);}}
  .head{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid var(--ink);
    padding-bottom:22px;margin-bottom:14px;}}
  .head h1{{font-weight:700;font-size:58px;letter-spacing:-.01em;}}
  .head .v{{text-align:right;font-family:"Space Mono",monospace;font-size:16px;color:var(--soft);
    line-height:1.7;letter-spacing:.04em;}}
  .sec{{margin-top:56px;}}
  .sect{{font-family:"Space Mono",monospace;font-size:18px;letter-spacing:.18em;text-transform:uppercase;
    color:var(--accent);margin-bottom:24px;border-bottom:2px solid var(--line);padding-bottom:12px;}}

  /* palettes */
  .prow{{display:flex;align-items:stretch;gap:24px;padding:14px 0;border-bottom:1px solid var(--line);}}
  .pname{{width:430px;flex:none;align-self:center;}}
  .pname b{{font-size:27px;font-weight:700;display:block;}}
  .pname .tp{{font-family:"Space Mono",monospace;font-size:13.5px;color:var(--soft);letter-spacing:.02em;
    display:block;margin-top:6px;line-height:1.5;}}
  .swrow{{display:flex;flex:1;gap:0;}}
  .sw{{flex:1;height:92px;position:relative;display:flex;flex-direction:column;justify-content:flex-end;
    padding:8px 10px;}}
  .sw .hex{{font-family:"Space Mono",monospace;font-size:13px;font-weight:700;}}
  .sw .cn{{font-size:12px;opacity:.85;}}
  .sw[style*="#FFFFFF"],.sw[style*="#FBFAF7"],.sw[style*="#F"],.sw[style*="#EF"],.sw[style*="#C9"],
  .sw[style*="#FFE"],.sw[style*="#FFD"],.sw[style*="#B6FF"]{{color:#15130d;}}
  .sw.dk{{color:var(--paper);}}

  /* fonts */
  .fgrid{{display:grid;grid-template-columns:1fr 1fr;gap:0;}}
  .fcell{{border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line);
    padding:20px 28px 18px;min-height:128px;display:flex;flex-direction:column;justify-content:center;}}
  .fcell:nth-child(2n){{border-inline-end:none;}}
  .samp{{font-size:52px;line-height:1.1;color:var(--ink);}}
  .fmeta{{display:flex;justify-content:space-between;align-items:baseline;margin-top:10px;}}
  .fn{{font-weight:700;font-size:19px;}}
  .fw{{font-family:"Space Mono",monospace;font-size:12.5px;color:var(--soft);letter-spacing:.02em;
    text-transform:uppercase;}}
  .fuse{{font-family:"Newsreader",serif;font-size:16px;color:#49433a;margin-top:3px;}}
  .subt{{font-family:"Space Mono",monospace;font-size:14px;letter-spacing:.14em;text-transform:uppercase;
    color:var(--ink);margin:18px 0 4px;}}

  /* logo specs */
  .logo{{display:flex;gap:30px;align-items:flex-start;flex-wrap:wrap;}}
  .lk{{flex:1;min-width:300px;}}
  .lkbox{{height:150px;border:3px solid var(--ink);display:flex;align-items:center;justify-content:center;
    font-family:"Space Mono",monospace;font-weight:700;font-size:20px;background:#fff;}}
  .lkn{{font-weight:700;font-size:20px;margin-top:12px;}}
  .lku{{font-family:"Newsreader",serif;font-size:16px;color:#49433a;}}
  .logo2{{display:flex;gap:46px;align-items:flex-end;margin-top:30px;flex-wrap:wrap;}}
  .favwrap{{display:flex;align-items:flex-end;gap:16px;}}
  .favb{{background:var(--ink);}} .favl{{font-family:"Space Mono",monospace;font-size:13px;color:var(--soft);}}
  .note{{font-family:"Newsreader",serif;font-size:18px;line-height:1.5;max-width:720px;color:#2c2920;}}
  .note b{{color:var(--accent);}}

  /* formats */
  .ftabs{{display:flex;gap:40px;flex-wrap:wrap;}}
  .ftab{{flex:1;min-width:460px;}}
  .ftt{{font-family:"Space Mono",monospace;font-size:14px;letter-spacing:.12em;text-transform:uppercase;
    color:var(--accent);margin-bottom:12px;}}
  table{{width:100%;border-collapse:collapse;font-size:16px;}}
  th{{text-align:left;font-family:"Space Mono",monospace;font-size:12px;letter-spacing:.08em;
    text-transform:uppercase;color:var(--soft);border-bottom:2px solid var(--ink);padding:8px 10px;}}
  td{{padding:9px 10px;border-bottom:1px solid var(--line);}}
  td:first-child{{font-weight:600;}}
  td:nth-child(2),td:nth-child(3){{font-family:"Space Mono",monospace;font-size:14px;}}
</style>
</head>
<body>
  <div class="canvas">
    <div class="head">
      <h1>Design Resources</h1>
      <div class="v">SKILL · graphic-designer<br>v{esc(data["version"])} · {esc(data["updated"])}<br>29 fonts · 13 palettes</div>
    </div>
    <div class="cap">fonts · colour palettes · logo specs · formats — the board for every design</div>

    <div class="sec"><div class="sect">01 — Colour palettes (by art direction)</div>
      {''.join(pal_rows)}
    </div>

    <div class="sec"><div class="sect">02 — Typefaces (local woff2)</div>
      <div class="subt">Arabic · {len(data["fonts"]["arabic"])} families — never letter-spaced</div>
      <div class="fgrid">{ar_cells}</div>
      <div class="subt" style="margin-top:28px">Latin · {len(data["fonts"]["latin"])} families</div>
      <div class="fgrid">{lat_cells}</div>
    </div>

    <div class="sec"><div class="sect">03 — Logo system & sizing</div>
      <div class="logo">{lock}</div>
      <div class="logo2">
        <div><div class="subt">Favicon test</div><div class="favwrap">{fav}</div></div>
        <div style="flex:1;min-width:360px">
          <div class="subt">Rules</div>
          <div class="note"><b>Monochrome:</b> {esc(ls["monochrome"])}<br>
          <b>Clear space:</b> {esc(ls["clear_space"])}<br>
          <b>Favicon:</b> {esc(ls["favicon_rule"])}<br>
          <b>Business card:</b> {esc(ls["business_card"]["trim_mm"])}mm, {esc(ls["business_card"]["bleed_mm"])}mm bleed,
          text ≥ {esc(ls["business_card"]["min_text_from_trim_mm"])}mm from trim.</div>
        </div>
      </div>
    </div>

    <div class="sec"><div class="sect">04 — Formats & sizes</div>
      <div class="ftabs">{t1}{t2}</div>
    </div>
  </div>
</body>
</html>"""

out = root / "resources/resources-board.html"
out.write_text(HTML, encoding="utf-8")
print("wrote", out, f"({len(HTML)} bytes)")
