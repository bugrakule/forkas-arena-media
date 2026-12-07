#!/usr/bin/env python3
"""Forkas Arena kart üretici (v2 – PRENSIPLER.md'ye göre).

Kullanım:  python3 render.py spec.json cikti_klasoru
spec.json: {"slides": [ {...}, ... ]}  — her slayt bir görsel olur.

Ortak alanlar: name, tag (seri etiketi), kicker (bağlam satırı: tarih/kapsam), source (kaynak satırı).

Post türleri (1080x1350):
  cover     : title, subtitle, highlights: [[etiket, metin], ...]
  fixtures  : title, groups: [{day, items: [{comp, time, teams, note}]}]   (ayrıntılı maç kartları)
  compact   : title, groups: [{day, items: [[saat, karşılaşma, not], ...]}] (sıkı fikstür listesi)
  spotlight : comp, home, away, info: [[etiket, değer], ...], points: [metin, ...]
  stat      : number, label, text, points: [metin, ...]
  list      : title, rows: [[sıra, isim, değer], ...], points (isteğe bağlı)
  text      : title, text
Hikâye (1080x1920): type "story"; title, number, text; isteğe bağlı home/away/info (maç kartı)
  ya da items (fixtures öğeleri).
Çıktı: JPEG (Instagram) + PNG. Taşma ya da küçük yazı varsa UYARI basar.
"""
import html, json, os, sys

GREEN = "#2ECC71"; BLUE = "#1E3A8A"; NAVY = "#0B1D2A"; WHITE = "#FFFFFF"
COMP_COLORS = {
    "Şampiyonlar Ligi": "#4F7DFF", "Avrupa Ligi": "#FF8A3D", "Konferans Ligi": "#2ECC71",
    "Süper Lig": "#E8475B", "EuroLeague": "#FF9F1C", "UFC": "#D7263D", "Basketbol": "#FF9F1C",
    "Voleybol": "#9B5DE5", "Formula 1": "#E10600", "Tenis": "#C6E13A", "Satranç": "#BFC7D5",
    "E-spor": "#00C2D1", "NBA": "#3D7BFF",
}

MARK = f'''<svg viewBox="0 0 1080 1080" width="{{s}}" height="{{s}}" aria-hidden="true">
<rect width="1080" height="1080" rx="540" fill="{GREEN}"/>
<g transform="translate(540 540) scale(1.4595) translate(-540 -540)">
<clipPath id="mc{{id}}"><circle cx="540" cy="540" r="330"/></clipPath>
<circle cx="540" cy="540" r="330" fill="{BLUE}"/>
<g clip-path="url(#mc{{id}})"><g transform="rotate(-20 540 540)" stroke="#fff" stroke-width="40" stroke-linecap="round" fill="none">
<path d="M300 540 Q420 548 530 540"/><path d="M530 540 Q660 525 860 270"/><path d="M530 540 Q660 555 860 810"/></g></g>
<g transform="rotate(-20 540 540)"><circle cx="300" cy="540" r="56" fill="{GREEN}" stroke="#fff" stroke-width="12"/></g>
</g></svg>'''

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)spx;height:%(H)spx;overflow:hidden;font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#F4F7FF;position:relative;
 background:radial-gradient(900px 700px at 100%% -5%%,rgba(46,204,113,.30),transparent 60%%),
            radial-gradient(1000px 900px at -10%% 105%%,rgba(46,98,255,.38),transparent 60%%),
            linear-gradient(170deg,#0C1D44 0%%,#081430 55%%,#050B1A 100%%)}
body:before{content:"";position:absolute;inset:0;opacity:.5;
 background-image:linear-gradient(rgba(255,255,255,.035) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(255,255,255,.035) 1.5px,transparent 1.5px);
 background-size:90px 90px;-webkit-mask-image:linear-gradient(180deg,#000 0%%,transparent 70%%)}
.wrap{position:absolute;inset:0;padding:%(PT)spx 84px %(PB)spx;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:16px}
.brand{font-family:'Inter Display',Inter;font-weight:800;font-size:24px;letter-spacing:.22em;color:#fff}
.tag{margin-left:auto;border:2px solid rgba(46,204,113,.65);color:#5BE38F;font-weight:700;font-size:24px;letter-spacing:.12em;padding:10px 22px;border-radius:999px;text-transform:uppercase;white-space:nowrap;background:rgba(46,204,113,.08)}
.kicker{margin-top:64px;display:flex;align-items:center;gap:16px;color:#5BE38F;font-weight:700;font-size:26px;letter-spacing:.16em;text-transform:uppercase}
.kicker:before{content:"";width:44px;height:4px;border-radius:2px;background:#2ECC71}
.main{flex:1;display:flex;flex-direction:column;margin-top:22px;min-height:0}
.main.mid{justify-content:center}
.st .hd,.st .kicker{zoom:1.3}
.st .main{zoom:1.18}
.st .ft{zoom:1.25}
.st .info{grid-template-columns:1fr}
.st .info div{display:flex;align-items:baseline;gap:20px;padding:18px 24px}
.st .info small{width:110px;flex:none}
.st .info b{margin-top:0}
h1{font-family:'Inter Display',Inter;font-weight:900;font-size:104px;line-height:.98;letter-spacing:-.035em}
h2{font-family:'Inter Display',Inter;font-weight:900;font-size:66px;line-height:1.04;letter-spacing:-.03em;margin-bottom:40px}
.sub{font-size:36px;line-height:1.45;color:#AFC0E3;font-weight:500;margin-top:32px}
.hl{margin-top:44px;display:flex;flex-direction:column;gap:16px}
.hl div{display:flex;flex-direction:column;gap:8px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.10);border-radius:26px;padding:22px 30px}
.hl b{font-size:26px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#5BE38F}
.hl span{font-size:36px;font-weight:600;line-height:1.3}
.day{font-size:26px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#8FA6D4;margin:34px 0 14px}
.day:first-child{margin-top:0}
.m{display:flex;gap:30px;align-items:center;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.10);border-radius:28px;padding:26px 32px;margin-bottom:18px}
.m .when{width:150px;flex:none;display:flex;flex-direction:column;gap:6px;padding-right:26px;border-right:2px solid rgba(255,255,255,.10)}
.m .when .tm{font-family:Anton,Impact,sans-serif;font-size:58px;line-height:1;color:#fff;letter-spacing:.01em}
.m .when .dd{font-size:26px;font-weight:600;color:#8FA6D4;line-height:1.2}
.m .what{flex:1;min-width:0}
.lbl{display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.lbl:before{content:"";width:14px;height:14px;border-radius:50%%;background:var(--c);box-shadow:0 0 18px var(--c)}
.teams{font-family:'Inter Display',Inter;font-size:42px;font-weight:800;margin-top:10px;line-height:1.12;letter-spacing:-.01em}
.note{font-size:26px;color:#9FB2D9;margin-top:8px;font-weight:500;line-height:1.35}
.c{display:flex;align-items:center;gap:28px;padding:20px 28px;margin-bottom:12px;background:rgba(255,255,255,.045);border:1.5px solid rgba(255,255,255,.08);border-radius:22px}
.c .t{width:110px;flex:none;font-family:Anton,Impact,sans-serif;font-size:44px;line-height:1;color:#5BE38F}
.c .n{flex:1;font-family:'Inter Display',Inter;font-size:40px;font-weight:700}
.c .x{font-size:24px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#0B1D2A;background:#FFD166;padding:8px 14px;border-radius:12px}
.chip{display:inline-flex;align-self:flex-start}
.vs{display:flex;flex-direction:column;gap:10px;margin:26px 0 36px}
.vs .tm{font-family:'Inter Display',Inter;font-size:92px;font-weight:900;line-height:.95;letter-spacing:-.035em}
.vs .v{align-self:flex-start;font-size:26px;font-weight:800;color:#0B1D2A;background:#2ECC71;letter-spacing:.14em;padding:6px 16px;border-radius:10px}
.info{display:grid;grid-template-columns:repeat(%(IC)s,1fr);gap:16px}
.info div{background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.10);border-radius:24px;padding:22px 24px}
.info small{display:block;font-size:24px;color:#8FA6D4;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.info b{display:block;font-size:34px;font-weight:700;margin-top:10px;line-height:1.2}
.pts{font-size:34px;margin-top:38px;display:flex;flex-direction:column;gap:20px}
.pts div{display:flex;gap:20px;font-size:inherit;line-height:1.45;font-weight:500;color:#D5DEF2}
.pts div:before{content:"";flex:none;width:12px;height:12px;border-radius:50%%;background:#2ECC71;margin-top:.62em}
.bigw{display:flex;align-items:baseline;gap:24px}
.unit{font-family:'Inter Display',Inter;font-weight:900;font-size:88px;color:#5BE38F;letter-spacing:-.02em}
.big{font-family:Anton,Impact,sans-serif;font-size:380px;line-height:.9;letter-spacing:-.01em;background:linear-gradient(180deg,#7CF2AA 0%%,#2ECC71 60%%,#1FA85A 100%%);-webkit-background-clip:text;color:transparent}
.label{font-family:'Inter Display',Inter;font-weight:800;font-size:54px;line-height:1.12;letter-spacing:-.02em;margin-top:28px}
.p{font-size:36px;line-height:1.5;color:#D5DEF2;font-weight:500;margin-top:28px}
.row{display:flex;align-items:center;gap:26px;padding:24px 0;border-bottom:1.5px solid rgba(255,255,255,.10);font-size:40px;font-weight:600}
.row .r{min-width:70px;height:70px;padding:0 14px;border-radius:35px;background:#2ECC71;color:#0B1D2A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px;flex:none}
.row .n{flex:1}.row .v{font-weight:800;color:#5BE38F}
.q{margin-top:auto;display:flex;align-items:center;gap:20px;background:#2ECC71;color:#06140C;font-family:'Inter Display',Inter;font-weight:800;font-size:36px;line-height:1.25;padding:28px 34px;border-radius:28px}
.q:before{content:"?";flex:none;width:56px;height:56px;border-radius:50%%;background:#06140C;color:#2ECC71;display:flex;align-items:center;justify-content:center;font-size:34px}
.ft{display:flex;align-items:center;gap:24px;padding-top:26px;margin-top:26px;font-size:24px;color:#8FA6D4;font-weight:500}
.ft .src{flex:1;line-height:1.35}
.dots{display:flex;gap:8px;align-items:center}
.dots i{width:12px;height:12px;border-radius:6px;background:rgba(255,255,255,.25)}
.dots i.on{width:40px;background:#2ECC71}
.sw{font-weight:700;color:#fff;white-space:nowrap}
"""

def esc(s): return html.escape(str(s if s is not None else ""))

def col(comp): return COMP_COLORS.get(comp, "#BFD0FF")

def fixture_item(it, day=None):
    c = col(it.get("comp"))
    parts = [x for x in (it.get("day") or day or "").split("|") if x]
    if it.get("time"): tm = it["time"]
    else: tm, parts = (parts[0] if parts else ""), parts[1:]
    when = (f'<div class="when"><span class="tm">{esc(tm)}</span>'
            + "".join(f'<span class="dd">{esc(x)}</span>' for x in parts) + '</div>')
    note = f'<div class="note">{esc(it["note"])}</div>' if it.get("note") else ''
    return (f'<div class="m" style="--c:{c}">{when}<div class="what"><div class="lbl">{esc(it.get("comp"))}</div>'
            f'<div class="teams">{esc(it.get("teams"))}</div>{note}</div></div>')

def info_grid(info):
    return '<div class="info">' + "".join(f'<div><small>{esc(a)}</small><b>{esc(b)}</b></div>' for a, b in info) + '</div>'

def points(pts):
    return ('<div class="pts">' + "".join(f'<div>{esc(p)}</div>' for p in pts) + '</div>') if pts else ''

def slide_html(sl, i, page, total):
    t = sl.get("type"); story = t == "story"
    W, H = 1080, (1920 if story else 1350)
    info = sl.get("info") or []
    if t == "cover":
        hl = "".join(f'<div><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in sl.get("highlights", []))
        body = f'<h1>{esc(sl.get("title"))}</h1><div class="sub">{esc(sl.get("subtitle"))}</div>' + (f'<div class="hl">{hl}</div>' if hl else '')
    elif t == "fixtures":
        g = "".join(fixture_item(it, gr.get("day")) for gr in sl["groups"] for it in gr["items"])
        h2 = f'<h2>{esc(sl.get("title"))}</h2>' if sl.get("title") else ''
        body = f'{h2}<div>{g}</div>'
    elif t == "compact":
        g = ""
        for gr in sl["groups"]:
            g += f'<div class="day">{esc(gr["day"])}</div>'
            for r in gr["items"]:
                x = f'<span class="x">{esc(r[2])}</span>' if len(r) > 2 and r[2] else ''
                g += f'<div class="c"><span class="t">{esc(r[0])}</span><span class="n">{esc(r[1])}</span>{x}</div>'
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{g}</div>' + points(sl.get("points"))
    elif t == "spotlight":
        body = (f'<div class="lbl" style="--c:{col(sl.get("comp"))}">{esc(sl.get("comp"))}</div>'
                f'<div class="vs"><div class="tm">{esc(sl.get("home"))}</div><div class="v">VS</div><div class="tm">{esc(sl.get("away"))}</div></div>'
                + info_grid(info) + points(sl.get("points")))
    elif t == "stat":
        unit = f'<span class="unit">{esc(sl["unit"])}</span>' if sl.get("unit") else ''
        body = (f'<div class="bigw"><div class="big">{esc(sl.get("number"))}</div>{unit}</div><div class="label">{esc(sl.get("label"))}</div>'
                + (f'<div class="p">{esc(sl.get("text"))}</div>' if sl.get("text") else '') + points(sl.get("points")))
    elif t == "list":
        rows = "".join(f'<div class="row"><div class="r">{esc(r[0])}</div><div class="n">{esc(r[1])}</div><div class="v">{esc(r[2])}</div></div>' for r in sl.get("rows", []))
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{rows}</div>' + points(sl.get("points"))
    elif t == "text":
        body = f'<h2>{esc(sl.get("title"))}</h2><div class="p">{esc(sl.get("text"))}</div>'
    elif story:
        parts = f'<h1 style="font-size:96px">{esc(sl.get("title"))}</h1>' if sl.get("title") else ''
        if sl.get("home"):
            parts += (f'<div class="lbl" style="--c:{col(sl.get("comp"))};margin-top:30px">{esc(sl.get("comp"))}</div>'
                      f'<div class="vs"><div class="tm" style="font-size:110px">{esc(sl["home"])}</div><div class="v">VS</div><div class="tm" style="font-size:110px">{esc(sl["away"])}</div></div>')
        if sl.get("number"):
            parts += f'<div class="big" style="font-size:230px;margin-top:30px">{esc(sl["number"])}</div>'
        if sl.get("text"):
            parts += f'<div class="p" style="font-size:48px">{esc(sl["text"])}</div>'
        if sl.get("items"):
            parts += '<div style="margin-top:36px">' + "".join(fixture_item(it) for it in sl["items"]) + '</div>'
        if info:
            parts += '<div style="margin-top:36px">' + info_grid(info) + '</div>'
        if sl.get("points"):
            parts += points(sl["points"]).replace('class="pts"', 'class="pts" style="font-size:40px"')
        body = parts
    else:
        raise SystemExit(f"bilinmeyen tür: {t}")
    if sl.get("question"):
        body = f'<div>{body}</div><div class="q">{esc(sl["question"])}</div>'
    kicker = f'<div class="kicker">{esc(sl.get("kicker"))}</div>' if sl.get("kicker") else ''
    tag = f'<span class="tag">{esc(sl.get("tag"))}</span>' if sl.get("tag") else ''
    if story or not total:
        pg = ''
    else:
        dots = "".join(f'<i class="{"on" if k == page else ""}"></i>' for k in range(1, total + 1))
        nxt = '<span class="sw">Kaydır →</span>' if page < total else ''
        pg = f'{nxt}<span class="dots">{dots}</span>'
    src = f'Kaynak: {esc(sl["source"])}' if sl.get("source") else ''
    css = CSS % {"W": W, "H": H, "F": 32, "PT": 250 if story else 70, "PB": 250 if story else 60,
                 "IC": min(max(len(info), 1), 3)}
    doc = (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>'
           f'<div class="wrap{" st" if story else ""}"><div class="hd">{MARK.format(s=60, id=i)}<span class="brand">FORKAS ARENA</span>{tag}</div>'
           f'{kicker}<div class="main{" mid" if t in ("stat","story") else ""}">{body}</div>'
           f'<div class="ft"><span class="src">{src}</span>{pg}</div></div></body></html>')
    return W, H, doc

CHECK_JS = """() => {
  const out = []; const W = innerWidth, H = innerHeight;
  const main = document.querySelector('.main');
  if (main.scrollHeight > main.clientHeight + 2) out.push('içerik dikeyde taşıyor (' + (main.scrollHeight - main.clientHeight) + ' px)');
  for (const el of document.querySelectorAll('.wrap *')) {
    const r = el.getBoundingClientRect();
    if (r.width && (r.right > W - 40 || r.bottom > H - 30)) { out.push('kenara taşan öğe: ' + el.className + ' ' + (el.textContent||'').slice(0,30)); break; }
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible') out.push('yatay kesilme: ' + el.className);
  }
  const free = main.clientHeight - [...main.children].reduce((a, c) => a + c.getBoundingClientRect().height, 0);
  const lim = main.classList.contains('mid') ? 0.45 : 0.3;
  if (free > main.clientHeight * lim) out.push('sayfanın büyük kısmı boş (' + Math.round(free) + ' px) – içeriği büyüt ya da ekle');
  return out;
}"""

def render(spec_path, out_dir):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    spec = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    slides = spec["slides"]
    posts = [s for s in slides if s.get("type") != "story"]
    total = len(posts) if len(posts) > 1 else 0
    outs, warns = [], []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg_no = 0
        for i, sl in enumerate(slides, 1):
            if sl.get("type") != "story": pg_no += 1
            W, H, doc = slide_html(sl, i, pg_no, total)
            page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            page.set_content(doc); page.wait_for_timeout(150)
            name = sl.get("name") or f"{i:02d}"
            for w in page.evaluate(CHECK_JS): warns.append(f"UYARI {name}: {w}")
            png = os.path.join(out_dir, name + ".png"); page.screenshot(path=png); page.close()
            jpg = os.path.join(out_dir, name + ".jpg")
            Image.open(png).convert("RGB").save(jpg, quality=92)
            outs.append(jpg)
        b.close()
    print("\n".join(outs + warns))

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
