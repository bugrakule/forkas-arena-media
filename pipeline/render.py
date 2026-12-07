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
  list      : title, rows: [[sıra, isim, değer], ...]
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
body{width:%(W)spx;height:%(H)spx;overflow:hidden;font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#fff;
 background:linear-gradient(160deg,#21419A 0%%,#16307A 50%%,#0B1D2A 100%%);position:relative;font-size:%(F)spx}
body:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.028) 0 2px,transparent 2px 26px)}
body:after{content:"";position:absolute;left:0;top:0;right:0;height:12px;background:#2ECC71}
.wrap{position:absolute;inset:0;padding:%(PT)spx 80px %(PB)spx;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:18px}
.brand{font-weight:800;font-size:28px;letter-spacing:.16em}
.tag{margin-left:auto;background:#2ECC71;color:#0B1D2A;font-weight:800;font-size:26px;letter-spacing:.1em;padding:12px 24px;border-radius:999px;text-transform:uppercase;white-space:nowrap}
.kicker{margin-top:44px;color:#2ECC71;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase}
.main{flex:1;display:flex;flex-direction:column;margin-top:18px;min-height:0}
.main.mid{justify-content:center}
.st .hd,.st .kicker{zoom:1.3}
.st .main{zoom:1.18}
.st .ft{zoom:1.25}
.st .info{grid-template-columns:1fr}
.st .info div{display:flex;align-items:baseline;gap:20px;padding:14px 20px}
.st .info small{width:110px;flex:none}
.st .info b{margin-top:0}
h1{font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-.025em}
h2{font-weight:800;font-size:64px;line-height:1.05;letter-spacing:-.02em;margin-bottom:22px}
.sub{font-size:38px;line-height:1.35;color:#DCE6FF;font-weight:500;margin-top:26px}
.hl{margin-top:44px;display:flex;flex-direction:column;gap:18px}
.hl div{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.08);border-radius:22px;padding:24px 28px;font-size:36px;font-weight:600;line-height:1.25}
.hl b{flex:none;min-width:150px;text-align:center;background:#fff;color:#0B1D2A;font-size:26px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:10px 14px;border-radius:12px}
.day{font-size:26px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#BFD0FF;margin:16px 0 10px;display:flex;align-items:center;gap:14px}
.day:after{content:"";flex:1;height:2px;background:rgba(255,255,255,.18)}
.day:first-child{margin-top:0}
.m{background:rgba(255,255,255,.08);border-radius:18px;padding:16px 26px;border-left:10px solid var(--c);margin-bottom:10px}
.mt{display:flex;align-items:center;gap:16px}
.pill{background:var(--c);color:#0B1D2A;font-size:24px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:7px 14px;border-radius:10px}
.time{margin-left:auto;font-size:44px;font-weight:800;color:#2ECC71;font-variant-numeric:tabular-nums}
.teams{font-size:42px;font-weight:800;margin-top:6px;line-height:1.1}
.note{font-size:26px;color:#C9D6F5;margin-top:4px;font-weight:500;line-height:1.3}
.c{display:flex;align-items:baseline;gap:24px;padding:10px 0;border-bottom:2px solid rgba(255,255,255,.1)}
.c .t{width:120px;flex:none;font-size:36px;font-weight:800;color:#2ECC71;font-variant-numeric:tabular-nums}
.c .n{flex:1;font-size:38px;font-weight:700}
.c .x{font-size:26px;font-weight:700;color:#0B1D2A;background:#FFD166;padding:5px 12px;border-radius:9px}
.vs{display:flex;flex-direction:column;gap:6px;margin:30px 0 34px}
.vs .tm{font-size:92px;font-weight:800;line-height:1;letter-spacing:-.02em}
.vs .v{font-size:34px;font-weight:800;color:#2ECC71;letter-spacing:.2em}
.info{display:grid;grid-template-columns:repeat(%(IC)s,1fr);gap:14px}
.info div{background:rgba(255,255,255,.08);border-radius:18px;padding:18px 20px}
.info small{display:block;font-size:26px;color:#BFD0FF;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.info b{display:block;font-size:36px;font-weight:800;margin-top:6px;line-height:1.15}
.pts{font-size:36px;margin-top:34px;display:flex;flex-direction:column;gap:16px}
.pts div{display:flex;gap:18px;font-size:inherit;line-height:1.35;font-weight:500;color:#E6EDFF}
.pts div:before{content:"";flex:none;width:16px;height:16px;border-radius:50%%;background:#2ECC71;margin-top:16px}
.big{font-weight:800;font-size:340px;line-height:.85;letter-spacing:-.05em;color:#2ECC71;margin-top:10px}
.label{font-weight:800;font-size:58px;line-height:1.1;margin-top:26px}
.p{font-size:38px;line-height:1.4;color:#E6EDFF;font-weight:500;margin-top:24px}
.row{display:flex;align-items:center;gap:26px;padding:22px 0;border-bottom:2px solid rgba(255,255,255,.14);font-size:42px;font-weight:600}
.row .r{min-width:70px;height:70px;padding:0 14px;border-radius:35px;background:#2ECC71;color:#0B1D2A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px;flex:none}
.row .n{flex:1}.row .v{font-weight:800;color:#2ECC71}
.q{margin-top:auto;background:#2ECC71;color:#0B1D2A;font-weight:800;font-size:36px;line-height:1.25;padding:24px 30px;border-radius:20px}
.ft{display:flex;align-items:flex-end;gap:24px;border-top:2px solid rgba(255,255,255,.16);padding-top:18px;margin-top:18px;font-size:26px;color:#C9D6F5;font-weight:500}
.ft .src{flex:1;line-height:1.3}
.ft .pg{white-space:nowrap;font-weight:800;color:#fff}
.ft .pg span{color:#2ECC71}
"""

def esc(s): return html.escape(str(s if s is not None else ""))

def col(comp): return COMP_COLORS.get(comp, "#BFD0FF")

def fixture_item(it):
    c = col(it.get("comp"))
    time = f'<span class="time">{esc(it["time"])}</span>' if it.get("time") else ''
    note = f'<div class="note">{esc(it["note"])}</div>' if it.get("note") else ''
    return (f'<div class="m" style="--c:{c}"><div class="mt"><span class="pill">{esc(it.get("comp"))}</span>{time}</div>'
            f'<div class="teams">{esc(it.get("teams"))}</div>{note}</div>')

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
        g = "".join(f'<div class="day">{esc(gr["day"])}</div>' + "".join(fixture_item(it) for it in gr["items"]) for gr in sl["groups"])
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{g}</div>'
    elif t == "compact":
        g = ""
        for gr in sl["groups"]:
            g += f'<div class="day">{esc(gr["day"])}</div>'
            for r in gr["items"]:
                x = f'<span class="x">{esc(r[2])}</span>' if len(r) > 2 and r[2] else ''
                g += f'<div class="c"><span class="t">{esc(r[0])}</span><span class="n">{esc(r[1])}</span>{x}</div>'
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{g}</div>'
    elif t == "spotlight":
        body = (f'<div><span class="pill" style="--c:{col(sl.get("comp"))};background:{col(sl.get("comp"))}">{esc(sl.get("comp"))}</span></div>'
                f'<div class="vs"><div class="tm">{esc(sl.get("home"))}</div><div class="v">KARŞI</div><div class="tm">{esc(sl.get("away"))}</div></div>'
                + info_grid(info) + points(sl.get("points")))
    elif t == "stat":
        body = (f'<div class="big">{esc(sl.get("number"))}</div><div class="label">{esc(sl.get("label"))}</div>'
                + (f'<div class="p">{esc(sl.get("text"))}</div>' if sl.get("text") else '') + points(sl.get("points")))
    elif t == "list":
        rows = "".join(f'<div class="row"><div class="r">{esc(r[0])}</div><div class="n">{esc(r[1])}</div><div class="v">{esc(r[2])}</div></div>' for r in sl.get("rows", []))
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{rows}</div>'
    elif t == "text":
        body = f'<h2>{esc(sl.get("title"))}</h2><div class="p">{esc(sl.get("text"))}</div>'
    elif story:
        parts = f'<h1 style="font-size:96px">{esc(sl.get("title"))}</h1>' if sl.get("title") else ''
        if sl.get("home"):
            parts += (f'<div style="margin-top:30px"><span class="pill" style="background:{col(sl.get("comp"))}">{esc(sl.get("comp"))}</span></div>'
                      f'<div class="vs"><div class="tm" style="font-size:110px">{esc(sl["home"])}</div><div class="v">KARŞI</div><div class="tm" style="font-size:110px">{esc(sl["away"])}</div></div>')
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
        nxt = ' · <span>Kaydır →</span>' if page < total else ''
        pg = f'<span class="pg">{page}/{total}{nxt}</span>'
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
