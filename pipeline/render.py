#!/usr/bin/env python3
"""Forkas Arena kart üretici (v4 – retro maç programı teması, PRENSIPLER.md'ye göre).

Kullanım:  python3 render.py spec.json cikti_klasoru
spec.json: {"slides": [ {...}, ... ]}  — her slayt bir görsel olur.

Ortak alanlar: name, tag (seri etiketi), kicker (bağlam satırı: tarih/kapsam), source (kaynak satırı).

Post türleri (1080x1350):
  cover     : title, subtitle, highlights: [[etiket, metin], ...]
  fixtures  : title, groups: [{day, items: [{comp, time, teams, note}]}], points (isteğe bağlı)   (ayrıntılı maç kartları)
  compact   : title, groups: [{day, items: [[saat, karşılaşma, not], ...]}] (sıkı fikstür listesi)
  spotlight : comp, home, away, info: [[etiket, değer], ...], points: [metin, ...]
  stat      : number, label, text, points: [metin, ...]
  list      : title, rows: [[sıra, isim, değer], ...], points (isteğe bağlı)
  text      : title, text
Hikâye (1080x1920): type "story"; title, number, text; isteğe bağlı home/away/info (maç kartı)
  ya da items (fixtures öğeleri).
Çıktı: JPEG (Instagram) + PNG. Taşma ya da küçük yazı varsa UYARI basar.
"""
import base64, html, json, os, re, sys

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

PAPER = "#EFE6D2"; INK = "#2B2B2B"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)spx;height:%(H)spx;overflow:hidden;font-family:Bitter,Georgia,serif;color:#1E3A8A;position:relative;background:#EFE6D2}
body:after{content:"";position:absolute;inset:0;pointer-events:none;background-image:radial-gradient(rgba(30,58,138,.12) 1.4px,transparent 1.6px);background-size:9px 9px;mix-blend-mode:multiply}
.bgart{position:absolute;inset:0}
.st-logo{height:112px;width:auto;object-fit:contain;display:block;margin-bottom:24px}
.oz{text-align:center;display:flex;flex-direction:column;align-items:center}
.oz-date{font-family:'Archivo Black',Inter,sans-serif;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#1E3A8A}
.oz-motif{margin-top:24px}
.oz-big{font-family:Anton,Impact,sans-serif;font-size:300px;line-height:1;color:#1E3A8A;margin-top:18px}
.oz-bl{font-family:'Archivo Black',Inter,sans-serif;font-size:40px;letter-spacing:.2em;text-transform:uppercase;color:#1E3A8A;margin-top:4px}
h1.oz-t{font-size:96px;line-height:1.02;margin-top:40px;max-width:900px}
.oz-line{width:120px;height:8px;margin:44px auto 0}
.oz-p{font-family:Bitter,serif;font-weight:600;font-size:38px;line-height:1.5;color:#2B2B2B;margin-top:32px;max-width:820px}
.sb{margin-top:44px;border-top:6px solid #1E3A8A;border-bottom:6px solid #1E3A8A}
.sbh{display:flex;align-items:center;gap:12px;font-family:'Archivo Black',Inter,sans-serif;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:#1E3A8A;padding:16px 0 4px}
.sbr{display:flex;align-items:center;gap:22px;padding:20px 0}
.sbr + .sbr{border-top:3px dashed #1E3A8A}
.sbl{width:84px;height:96px;display:flex;align-items:center;justify-content:center;flex:none}.sbl img{max-width:84px;max-height:96px;object-fit:contain}
.sbn{flex:1;font-family:'Archivo Black',Inter,sans-serif;font-size:46px;line-height:1.1;text-transform:uppercase;color:#1E3A8A;letter-spacing:.01em}
.sbg{font-family:Bitter,serif;font-weight:600;font-size:26px;line-height:1.35;text-transform:none;letter-spacing:0;color:#2B2B2B;margin-top:8px}
.sbs{font-family:Anton,Impact,sans-serif;font-size:96px;line-height:1;color:#1E3A8A;min-width:130px;text-align:right}
.sbr.w .sbs{color:#1E3A8A;text-shadow:5px 5px 0 #2ECC71}
.sbr.l .sbs{text-shadow:none}
.note-card{margin-top:48px;background:#1E3A8A;color:#EFE6D2;font-weight:600;font-size:38px;line-height:1.5;padding:30px 34px;box-shadow:10px 10px 0 #2ECC71;border-left:14px solid #2ECC71}
.vs .v.vsc{width:auto;height:auto;border-radius:0;padding:6px 22px;font-size:64px;background:#2ECC71;color:#1E3A8A;border:5px solid #1E3A8A;box-shadow:6px 6px 0 #1E3A8A}
.per{display:flex;gap:0;margin-top:30px}
.per .pc{flex:1;padding:6px 8px;text-align:center}.per .pc + .pc{border-left:3px solid #1E3A8A}
.per small{display:block;font-family:'Archivo Black',Inter,sans-serif;font-size:20px;letter-spacing:.08em;color:#1E3A8A;text-transform:uppercase}
.per b{display:block;font-family:Anton,Impact,sans-serif;font-weight:400;font-size:48px;line-height:1.1;color:#1E3A8A}
.accbar{position:absolute;left:0;right:0;height:8px;z-index:1}
.cmpl{height:60px;margin:-12px 0 -12px 18px;flex:none}
.stripes{position:absolute;left:0;right:0;height:%(SH)spx;background:repeating-linear-gradient(90deg,#1E3A8A 0 60px,#2ECC71 60px 120px,#EFE6D2 120px 140px)}
.wrap{position:absolute;inset:0;padding:%(PT)spx 80px %(PB)spx;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:14px}
.brand{font-family:'Archivo Black',Inter,sans-serif;font-size:26px;letter-spacing:.12em;color:#1E3A8A}
.tag{margin-left:auto;font-family:'Archivo Black',Inter,sans-serif;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#1E3A8A;white-space:nowrap}
.kicker{align-self:flex-start;margin-top:34px;background:#1E3A8A;color:#EFE6D2;font-family:'Archivo Black',Inter,sans-serif;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:10px 22px;transform:rotate(-1.5deg);max-width:100%%;line-height:1.35}
.main{flex:1;display:flex;flex-direction:column;margin-top:44px;min-height:0}
.main.mid{justify-content:center}
.st .hd,.st .kicker{zoom:1.25}
.st .main{zoom:1.15}
.st .ft{zoom:1.2}
.st .info{grid-template-columns:1fr}
h1{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:150px;line-height:.98;text-transform:uppercase;color:#1E3A8A;text-shadow:6px 6px 0 #2ECC71;letter-spacing:.005em}
h2{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:84px;line-height:.95;text-transform:uppercase;color:#1E3A8A;text-shadow:4px 4px 0 #2ECC71;margin-bottom:30px}
.sub{font-weight:600;font-size:36px;line-height:1.38;color:#2B2B2B;margin-top:36px}
.vt{display:flex;align-items:center;gap:22px}.vt .vl{width:96px;height:118px;object-fit:contain;flex:none;filter:drop-shadow(3px 3px 0 rgba(30,58,138,.3))}
.gm{border-top:5px solid #1E3A8A;padding:16px 2px 14px}
.gm .r{display:flex;align-items:center;gap:14px}
.gm .tn{flex:1;font-family:Anton,Impact,sans-serif;font-size:44px;line-height:1;text-transform:uppercase;color:#1E3A8A;white-space:nowrap;overflow:hidden}
.gm .tn.a{text-align:right}
.gm .sc{font-family:Anton,Impact,sans-serif;font-size:58px;line-height:1;color:#1E3A8A;background:#2ECC71;border:4px solid #1E3A8A;padding:4px 14px;min-width:120px;text-align:center}
.gm .sc.tr{background:#FDE68A}
.gm .g{display:flex;gap:18px;margin-top:12px;font-family:Bitter,serif;font-size:25px;line-height:1.42;color:#2B2B2B}
.gm .g div{flex:1}.gm .g div:last-child{text-align:right}
.bd.lg{background:none;box-shadow:none;border:0;border-radius:0;width:62px;height:76px}.bd.lg img{width:100%%;height:100%%;object-fit:contain;filter:drop-shadow(2px 2px 0 rgba(30,58,138,.35))}
.bd{flex:none;width:60px;height:60px;border-radius:50%%;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black',Inter,sans-serif;font-size:17px;letter-spacing:.5px;box-shadow:3px 3px 0 #1E3A8A}
.hl{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:18px;padding-top:30px}
.hl div{border-top:5px solid #1E3A8A;padding:14px 4px 6px}
.hl b{display:block;font-family:Anton,Impact,sans-serif;font-weight:400;font-size:74px;line-height:1;color:#1E3A8A}
.hl b small{font-size:36px;color:#2ECC71;margin-left:8px;-webkit-text-stroke:1px #1E3A8A;text-transform:uppercase}
.hl span{display:block;font-weight:600;font-size:26px;line-height:1.4;color:#2B2B2B;margin-top:4px}
.day{font-family:'Archivo Black',Inter,sans-serif;font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:#1E3A8A;margin:30px 0 12px;border-bottom:3px solid #1E3A8A;padding-bottom:6px}
.day:first-child{margin-top:0}
.m{display:flex;gap:26px;align-items:center;border-top:5px solid #1E3A8A;padding:18px 4px 14px;margin-bottom:8px}
.m .when{width:150px;flex:none;display:flex;flex-direction:column;gap:4px;padding-right:22px;border-right:3px dashed #1E3A8A}
.m .when .tm{font-family:Anton,Impact,sans-serif;font-size:60px;line-height:1;color:#1E3A8A}
.m .when .dd{font-weight:700;font-size:24px;color:#2B2B2B;line-height:1.2}
.m .what{flex:1;min-width:0}
.lbl{display:flex;align-items:center;gap:12px;font-family:'Archivo Black',Inter,sans-serif;font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#1E3A8A}
.lbl:before{content:none}
.teams{font-family:Anton,Impact,sans-serif;font-size:48px;line-height:1.05;text-transform:uppercase;color:#1E3A8A;margin-top:8px}
.note{font-weight:600;font-size:26px;color:#2B2B2B;margin-top:8px;line-height:1.4}
.c{display:flex;align-items:center;gap:24px;padding:16px 0;border-bottom:3px dashed #1E3A8A}
.c .t{min-width:120px;flex:none;white-space:nowrap;margin-right:8px;font-family:Anton,Impact,sans-serif;font-size:50px;line-height:1;color:#1E3A8A;text-shadow:3px 3px 0 #2ECC71}
.c .n{flex:1;font-weight:700;font-size:36px;color:#2B2B2B;line-height:1.35}
.c .n .rl{height:42px;width:42px;object-fit:contain;vertical-align:-9px;margin-right:10px}
.c .x{font-family:'Archivo Black',Inter,sans-serif;font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:#EFE6D2;background:#1E3A8A;padding:8px 12px}
.vs{display:flex;flex-direction:column;gap:22px;margin:48px 0 40px}
.vs .tm{font-family:Anton,Impact,sans-serif;font-size:110px;line-height:.92;text-transform:uppercase;color:#1E3A8A;text-shadow:5px 5px 0 #2ECC71}
.vs .v{align-self:flex-start;width:84px;height:84px;border-radius:50%%;background:#2ECC71;border:4px solid #1E3A8A;color:#1E3A8A;font-family:'Archivo Black',Inter,sans-serif;font-size:30px;display:flex;align-items:center;justify-content:center}
.info{display:grid;grid-template-columns:repeat(%(IC)s,1fr);gap:16px}
.info div{border-top:5px solid #1E3A8A;padding:16px 4px 12px}
.info small{display:block;font-family:'Archivo Black',Inter,sans-serif;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:#1E3A8A}
.info b{display:block;font-weight:700;font-size:32px;color:#2B2B2B;margin-top:8px;line-height:1.35}
.pts{font-size:33px;margin-top:30px;display:flex;flex-direction:column}
.pts div{font-weight:600;line-height:1.4;color:#2B2B2B;padding:14px 0;border-top:3px dashed #1E3A8A}
.pts div:last-child{border-bottom:3px dashed #1E3A8A}
.bigw{display:flex;align-items:center;gap:40px}
.disc{flex:none;width:%(DS)spx;height:%(DS)spx;border-radius:50%%;background:#1E3A8A;box-shadow:14px 14px 0 #2ECC71;display:flex;flex-direction:column;align-items:center;justify-content:center}
.big{font-family:Anton,Impact,sans-serif;font-size:%(BF)spx;line-height:.92;color:#EFE6D2}
.unit{font-family:'Archivo Black',Inter,sans-serif;font-size:34px;letter-spacing:.3em;padding-left:.3em;color:#2ECC71;text-transform:uppercase}
.label{font-family:Anton,Impact,sans-serif;font-size:70px;line-height:1;text-transform:uppercase;color:#1E3A8A;flex:1}
.p{font-weight:600;font-size:34px;line-height:1.42;color:#2B2B2B;margin-top:24px}
.row{display:flex;align-items:center;gap:24px;padding:18px 0;border-bottom:3px dashed #1E3A8A}
.row .r{min-width:70px;height:70px;padding:0 12px;border-radius:35px;background:#1E3A8A;color:#EFE6D2;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black',Inter,sans-serif;font-size:28px;flex:none}
.row .n{flex:1;font-weight:700;font-size:38px;color:#2B2B2B}
.row .v{font-family:Anton,Impact,sans-serif;font-size:52px;color:#1E3A8A;text-shadow:3px 3px 0 #2ECC71}
.q{margin-top:auto;display:flex;align-items:center;gap:20px;background:#1E3A8A;color:#EFE6D2;font-weight:700;font-size:34px;line-height:1.3;padding:24px 28px;box-shadow:10px 10px 0 #2ECC71}
.q:before{content:"?";flex:none;width:60px;height:60px;border-radius:50%%;background:#2ECC71;color:#1E3A8A;font-family:Anton,Impact,sans-serif;display:flex;align-items:center;justify-content:center;font-size:40px}
.ft{display:flex;align-items:center;gap:22px;padding-top:22px;margin-top:22px;font-size:24px;color:#3A3A3A;font-weight:600}
.ft .src{flex:1;line-height:1.35}
.dots{display:flex;gap:8px;align-items:center}
.dots i{width:16px;height:16px;background:rgba(30,58,138,.25)}
.dots i.on{width:44px;background:#1E3A8A;box-shadow:3px 3px 0 #2ECC71}
.sw{font-family:'Archivo Black',Inter,sans-serif;letter-spacing:.06em;font-size:24px;color:#1E3A8A;white-space:nowrap}
"""


# ---------------------------------------------------------------- arka plan çizimleri (kodla, fotoğraf yok)
import random as _rnd
BG_KINDS = ["taktik", "defter", "tahta"]
BG_DEFAULT = "auto"   # slaytta "bg": taktik | defter | tahta | basketbol | voleybol | tenis | f1 | dovus | satranc | espor | yok; "sport" alanı ipucu verir

def _pitch(x, y, w, h, stroke, sw, op, dash=""):
    """Dikey futbol sahası çizgileri."""
    d = f' stroke-dasharray="{dash}"' if dash else ''
    cx = x + w / 2; pb_w, pb_h = w * .58, h * .16; gb_w, gb_h = w * .27, h * .055
    return (f'<g fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="round"{d}>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}"/>'
            f'<circle cx="{cx}" cy="{y+h/2}" r="{w*.14}"/>'
            f'<rect x="{cx-pb_w/2}" y="{y}" width="{pb_w}" height="{pb_h}"/><rect x="{cx-gb_w/2}" y="{y}" width="{gb_w}" height="{gb_h}"/>'
            f'<rect x="{cx-pb_w/2}" y="{y+h-pb_h}" width="{pb_w}" height="{pb_h}"/><rect x="{cx-gb_w/2}" y="{y+h-gb_h}" width="{gb_w}" height="{gb_h}"/>'
            f'<path d="M{cx-w*.11} {y+pb_h} A{w*.12} {w*.12} 0 0 0 {cx+w*.11} {y+pb_h}"/>'
            f'<path d="M{cx-w*.11} {y+h-pb_h} A{w*.12} {w*.12} 0 0 1 {cx+w*.11} {y+h-pb_h}"/></g>')

def _marks(r, x, y, w, h, n, col, op, sw):
    out = []
    for k in range(n):
        px, py = x + r.uniform(.1, .9) * w, y + r.uniform(.08, .92) * h
        if k % 2:
            out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="18" fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{op}"/>')
        else:
            out.append(f'<path d="M{px-16:.0f} {py-16:.0f}L{px+16:.0f} {py+16:.0f}M{px+16:.0f} {py-16:.0f}L{px-16:.0f} {py+16:.0f}" stroke="{col}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="round"/>')
    for k in range(4):  # kesikli koşu okları
        x1, y1 = x + r.uniform(.15, .85) * w, y + r.uniform(.15, .85) * h
        x2, y2 = x1 + r.uniform(-260, 260), y1 + r.uniform(-260, 260)
        cxp, cyp = (x1 + x2) / 2 + r.uniform(-120, 120), (y1 + y2) / 2 + r.uniform(-120, 120)
        out.append(f'<path d="M{x1:.0f} {y1:.0f} Q{cxp:.0f} {cyp:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{op}" stroke-dasharray="14 14" stroke-linecap="round" marker-end="url(#ok)"/>')
    return "".join(out)


# ---- spora özel saha/arena çizimleri
def _g(inner, sw=4, op=.14, col="#1E3A8A", extra=""):
    return f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round" {extra}>{inner}</g>'

def _basket(W, H):
    x, y, w, h = 90, 70, W - 180, H - 140; cx = x + w / 2; kw, kh = w * .32, h * .2
    arc_r = w * .44
    i = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}"/>'
         f'<circle cx="{cx}" cy="{y+h/2}" r="{w*.12}"/>'
         f'<rect x="{cx-kw/2}" y="{y}" width="{kw}" height="{kh}"/><rect x="{cx-kw/2}" y="{y+h-kh}" width="{kw}" height="{kh}"/>'
         f'<circle cx="{cx}" cy="{y+kh}" r="{kw/2}"/><circle cx="{cx}" cy="{y+h-kh}" r="{kw/2}"/>'
         f'<path d="M{cx-arc_r} {y} V{y+h*.08} A{arc_r} {arc_r} 0 0 0 {cx+arc_r} {y+h*.08} V{y}"/>'
         f'<path d="M{cx-arc_r} {y+h} V{y+h*.92} A{arc_r} {arc_r} 0 0 1 {cx+arc_r} {y+h*.92} V{y+h}"/>')
    hoops = (f'<circle cx="{cx}" cy="{y+h*.045}" r="18" fill="none" stroke="#2ECC71" stroke-width="5" stroke-opacity=".45"/>'
             f'<circle cx="{cx}" cy="{y+h*.955}" r="18" fill="none" stroke="#2ECC71" stroke-width="5" stroke-opacity=".45"/>')
    return _g(i) + hoops

def _voley(W, H):
    x, y, w, h = 150, 110, W - 300, H - 220; ny = y + h / 2
    i = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><line x1="{x}" y1="{y+h/3}" x2="{x+w}" y2="{y+h/3}"/>'
         f'<line x1="{x}" y1="{y+2*h/3}" x2="{x+w}" y2="{y+2*h/3}"/>')
    net = (f'<defs><pattern id="ag" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" fill="none" stroke="#1E3A8A" stroke-opacity=".2" stroke-width="2"/></pattern></defs>'
           f'<rect x="{x-50}" y="{ny-26}" width="{w+100}" height="52" fill="url(#ag)"/>'
           f'<line x1="{x-50}" y1="{ny-26}" x2="{x+w+50}" y2="{ny-26}" stroke="#1E3A8A" stroke-opacity=".3" stroke-width="8"/>')
    ball = _g(f'<circle cx="{x+w*.78}" cy="{y+h*.2}" r="60"/><path d="M{x+w*.78-60} {y+h*.2} Q{x+w*.78} {y+h*.2-30} {x+w*.78+42} {y+h*.2-42}"/>'
              f'<path d="M{x+w*.78} {y+h*.2+60} Q{x+w*.78-10} {y+h*.2} {x+w*.78+30} {y+h*.2-52}"/>', 4, .3, "#2ECC71")
    return _g(i) + net + ball

def _tenis(W, H):
    x, y, w, h = 130, 80, W - 260, H - 160; sx = w * .125; ny = y + h / 2; sv = h * .27
    i = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><line x1="{x+sx}" y1="{y}" x2="{x+sx}" y2="{y+h}"/>'
         f'<line x1="{x+w-sx}" y1="{y}" x2="{x+w-sx}" y2="{y+h}"/>'
         f'<line x1="{x+sx}" y1="{ny-sv}" x2="{x+w-sx}" y2="{ny-sv}"/><line x1="{x+sx}" y1="{ny+sv}" x2="{x+w-sx}" y2="{ny+sv}"/>'
         f'<line x1="{x+w/2}" y1="{ny-sv}" x2="{x+w/2}" y2="{ny+sv}"/>')
    net = f'<line x1="{x-40}" y1="{ny}" x2="{x+w+40}" y2="{ny}" stroke="#1E3A8A" stroke-opacity=".3" stroke-width="10" stroke-dasharray="4 6"/>'
    ball = f'<circle cx="{x+w*.72}" cy="{y+h*.18}" r="34" fill="#C6E13A" fill-opacity=".45"/>'
    return _g(i) + net + ball

def _f1(W, H):
    path = (f'M{W*.2} {H*.82} C{W*.05} {H*.82} {W*.05} {H*.6} {W*.18} {H*.55} L{W*.45} {H*.45} '
            f'C{W*.6} {H*.4} {W*.5} {H*.22} {W*.65} {H*.16} C{W*.85} {H*.1} {W*.95} {H*.3} {W*.85} {H*.45} '
            f'L{W*.78} {H*.62} C{W*.72} {H*.75} {W*.9} {H*.8} {W*.8} {H*.86} Z')
    trk = (f'<path d="{path}" fill="none" stroke="#1E3A8A" stroke-opacity=".12" stroke-width="70" stroke-linejoin="round"/>'
           f'<path d="{path}" fill="none" stroke="#EFE6D2" stroke-opacity=".9" stroke-width="54" stroke-linejoin="round"/>'
           f'<path d="{path}" fill="none" stroke="#1E3A8A" stroke-opacity=".18" stroke-width="3" stroke-dasharray="22 18"/>')
    chk = "".join(f'<rect x="{W*.36+(k%6)*14:.0f}" y="{H*.82-33+(k//6)*14 + 0:.0f}" width="14" height="14" fill="#1E3A8A" fill-opacity="{.35 if (k%6+k//6)%2 else 0}"/>' for k in range(30))
    return trk + chk

def _dovus(W, H):
    cx, cy = W / 2, H / 2
    def octa(r):
        import math
        pts = " ".join(f"{cx+r*math.cos(math.radians(22.5+45*k)):.0f},{cy+r*math.sin(math.radians(22.5+45*k)):.0f}" for k in range(8))
        return f'<polygon points="{pts}"/>'
    return (_g(octa(min(W, H) * .46) + octa(min(W, H) * .43), 6, .14) +
            _g(f'<circle cx="{cx}" cy="{cy}" r="{min(W,H)*.12}"/>', 4, .2, "#2ECC71"))

def _satranc(W, H):
    s = 120; cells = []
    for r_ in range(H // s + 1):
        for c_ in range(W // s + 1):
            if (r_ + c_) % 2: cells.append(f'<rect x="{c_*s}" y="{r_*s}" width="{s}" height="{s}"/>')
    return f'<g fill="#1E3A8A" fill-opacity=".055">{"".join(cells)}</g>' + _g(f'<rect x="{s}" y="{s}" width="{W-2*s}" height="{H-2*s}"/>', 4, .12)

def _espor(W, H):
    grid = (f'<defs><pattern id="px" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#1E3A8A" fill-opacity=".12"/></pattern></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#px)"/>')
    cx, cy = W * .76, H * .28
    hud = _g(f'<circle cx="{cx}" cy="{cy}" r="120"/><circle cx="{cx}" cy="{cy}" r="60"/>'
             f'<path d="M{cx-170} {cy}H{cx-70}M{cx+70} {cy}H{cx+170}M{cx} {cy-170}V{cy-70}M{cx} {cy+70}V{cy+170}"/>', 5, .2, "#2ECC71")
    corners = _g(f'<path d="M60 140V60H140M{W-140} 60H{W-60}V140M60 {H-140}V{H-60}H140M{W-140} {H-60}H{W-60}V{H-140}"/>', 6, .18)
    return grid + hud + corners

SPORT_BG = {"basketbol": _basket, "voleybol": _voley, "tenis": _tenis, "f1": _f1, "dovus": _dovus, "satranc": _satranc, "espor": _espor}
SPORT_KEYS = [
    ("basketbol", ["basketbol", "euroleague", "eurocup", "nba", "basketball", "bsl"]),
    ("voleybol", ["voleybol", "sultanlar", "volleyball", "cev"]),
    ("tenis", ["tenis", "atp", "wta", "grand slam", "wimbledon", "roland", "us open", "avustralya açık"]),
    ("f1", ["formula", "f1", "grand prix", "gp ", "motor sporları"]),
    ("dovus", ["ufc", "boks", "mma", "dövüş", "güreş", "kick"]),
    ("satranc", ["satranç", "chess", "fide"]),
    ("espor", ["e-spor", "espor", "esports", "valorant", "league of legends", "cs2", "counter-strike"]),
]

def spor_tahmin(sl):
    sp = str(sl.get("sport") or "").lower()
    if sp in SPORT_BG or sp == "futbol": return sp
    txt = " ".join(str(sl.get(k, "")) for k in ("sport", "tag", "kicker", "title", "comp", "label")).lower()
    txt += " " + json.dumps(sl.get("groups", "")) .lower() + " " + json.dumps(sl.get("items", "")).lower()
    if sl.get("sport"): txt = str(sl["sport"]).lower()
    scores = {k: sum(txt.count(w) for w in ws) for k, ws in SPORT_KEYS}
    best = max(scores, key=scores.get)
    foot = sum(txt.count(w) for w in ["futbol", "süper lig", "şampiyonlar ligi", "avrupa ligi", "konferans", "gol", "uefa", "fifa"])
    return best if scores[best] > foot and scores[best] > 0 else "futbol"

def arka_plan(kind, W, H, seed):
    r = _rnd.Random(seed)
    arrow = ('<defs><marker id="ok" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
             '<path d="M0 0L10 5L0 10z" fill="#1E3A8A" fill-opacity=".22"/></marker></defs>')
    if kind in SPORT_BG:
        body = SPORT_BG[kind](W, H)
    elif kind == "taktik":   # tebeşirli taktik çizimi
        body = _pitch(70, 60, W - 140, H - 120, "#1E3A8A", 4, .13) + _marks(r, 70, 60, W - 140, H - 120, 14, "#1E3A8A", .2, 5)
    elif kind == "sampiyonlar":   # ŞL gecesi: yıldızlı gece şeridi, ışık kuleleri, tribün kavisleri (UEFA işareti yok)
        stars = ""
        for k in range(46):
            x, y, rr = r.uniform(0, W), r.uniform(0, H * .5), r.uniform(6, 15)
            pts = " ".join(f"{x+rr*(1 if j%2==0 else .42)*__import__('math').cos(__import__('math').pi/2+j*__import__('math').pi/5):.1f},{y-rr*(1 if j%2==0 else .42)*__import__('math').sin(__import__('math').pi/2+j*__import__('math').pi/5):.1f}" for j in range(10))
            stars += f'<polygon points="{pts}" fill="#1E3A8A" fill-opacity="{r.uniform(.16,.34):.2f}"/>'
        sky = (f'<defs><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E3A8A" stop-opacity=".24"/>'
               f'<stop offset="1" stop-color="#1E3A8A" stop-opacity="0"/></linearGradient></defs><rect width="{W}" height="{H*.45}" fill="url(#gk)"/>')
        beams = "".join(f'<path d="M{bx} -10 L{bx+dx-160} {H*.62} L{bx+dx+160} {H*.62} Z" fill="#FFFFFF" fill-opacity=".22"/>'
                        f'<rect x="{bx-34}" y="-6" width="68" height="34" rx="6" fill="#1E3A8A" fill-opacity=".22"/>' for bx, dx in ((120, 260), (W - 120, -260)))
        bowl = "".join(f'<path d="M-40 {H-k*58} Q{W/2} {H-240-k*70} {W+40} {H-k*58}" fill="none" stroke="#1E3A8A" stroke-opacity="{.16-k*.025:.3f}" stroke-width="5"/>' for k in range(5))
        body = sky + beams + stars + bowl
    elif kind == "avrupa":   # Perşembe gecesi: turuncu hız çizgileri + saha
        lines = "".join(f'<line x1="{-200+k*150}" y1="{H}" x2="{300+k*150}" y2="0" stroke="#F28C28" stroke-opacity="{.07 if k%2 else .13}" stroke-width="{26 if k%3 else 8}"/>' for k in range(14))
        body = lines + _pitch(70, 60, W - 140, H - 120, "#1E3A8A", 4, .10)
    elif kind == "konferans":   # yeşil dalga halkaları
        rings = "".join(f'<circle cx="{W*.85}" cy="{H*.2}" r="{90+k*95}" fill="none" stroke="#2ECC71" stroke-opacity="{.22-k*.018:.3f}" stroke-width="{14 if k%2 else 5}"/>' for k in range(11))
        body = rings + _pitch(70, 60, W - 140, H - 120, "#1E3A8A", 3, .08)
    elif kind == "superlig":   # Süper Lig: kırmızı-beyaz tribün şeritleri, saha
        stands = "".join(f'<path d="M-40 {H-k*64} Q{W/2} {H-200-k*76} {W+40} {H-k*64}" fill="none" stroke="{"#E30A17" if k%2==0 else "#1E3A8A"}" stroke-opacity="{.16 if k%2==0 else .10}" stroke-width="{22 if k%2==0 else 6}"/>' for k in range(6))
        body = _pitch(70, 60, W - 140, H - 120, "#1E3A8A", 4, .10) + stands
    elif kind == "milli":   # Milli maç: dalgalanan kırmızı şerit ve ay-yıldızsız sade bayrak dalgası
        waves = "".join(f'<path d="M-50 {y} C{W*.25} {y-70} {W*.5} {y+70} {W+50} {y-10}" fill="none" stroke="#E30A17" stroke-opacity="{op}" stroke-width="{sw}"/>' for y, op, sw in ((H*.12, .22, 60), (H*.2, .12, 24), (H*.86, .18, 50), (H*.93, .10, 18)))
        body = waves + _pitch(70, 60, W - 140, H - 120, "#1E3A8A", 3, .08)
    elif kind == "bayram":   # dini bayram: ince çizgili sekiz köşeli yıldız rozetleri (geometrik motif), yeşil-lacivert
        import math
        def star(cx, cy, r, op):
            pts = []
            for k in range(16):
                rr = r if k % 2 == 0 else r * 0.62
                a = math.pi / 8 * k
                pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
            return f'<polygon points="{" ".join(pts)}" fill="none" stroke="#2ECC71" stroke-opacity="{op}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r*0.38:.1f}" fill="none" stroke="#1E3A8A" stroke-opacity="{op*0.8}" stroke-width="2"/>'
        body = "".join(star(x, y, 70, .22) for x in range(90, W, 220) for y in (190, H - 190)) + "".join(star(x, y, 46, .10) for x in (60, W - 60) for y in range(330, H - 300, 170))
    elif kind == "yilbasi":   # yılbaşı: skorbord ampul noktaları + konfeti şeritleri
        import random
        rnd = random.Random(seed)
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#1E3A8A" fill-opacity=".16"/>' for x in range(60, W, 36) for y in (170, 206, H - 206, H - 170))
        def _cf():
            x = rnd.choice([rnd.randint(30, 160), rnd.randint(W-160, W-30)]); y = rnd.randint(240, H-260)
            return f'<rect x="{x}" y="{y}" width="{rnd.randint(10,22)}" height="{rnd.randint(26,44)}" fill="{rnd.choice(["#2ECC71","#1E3A8A","#E30A17"])}" fill-opacity=".55" transform="rotate({rnd.randint(-50,50)} {x} {y})"/>'
        conf = "".join(_cf() for _ in range(34))
        body = dots + conf
    elif kind == "anma":   # anma günleri: sade kâğıt, ince çift çerçeve, süs yok
        body = f'<rect x="44" y="140" width="{W-88}" height="{H-280}" fill="none" stroke="#1E3A8A" stroke-opacity=".35" stroke-width="3"/><rect x="58" y="154" width="{W-116}" height="{H-308}" fill="none" stroke="#1E3A8A" stroke-opacity=".18" stroke-width="1.5"/>'
    elif kind == "defter":  # taktik defteri: kareli kâğıt, spiral, kalem çizimi, hakem kartları
        grid = (f'<defs><pattern id="kr" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#1E3A8A" stroke-opacity=".08" stroke-width="2"/></pattern></defs>'
                f'<rect width="{W}" height="{H}" fill="url(#kr)"/><line x1="58" y1="0" x2="58" y2="{H}" stroke="#D7263D" stroke-opacity=".25" stroke-width="3"/>')
        rings = "".join(f'<circle cx="26" cy="{y}" r="9" fill="#EFE6D2" stroke="#1E3A8A" stroke-opacity=".3" stroke-width="3"/>' for y in range(90, H - 60, 64))
        sketch = _pitch(W * .42, H * .1, W * .5, H * .62, "#1E3A8A", 3, .16) + _marks(r, W * .42, H * .1, W * .5, H * .62, 10, "#1E3A8A", .22, 4)
        cards = (f'<g transform="translate({W-58} {H*.40}) rotate(10)"><rect width="120" height="170" rx="12" fill="#F2C230" fill-opacity=".8"/></g>'
                 f'<g transform="translate({W-44} {H*.40+150}) rotate(-6)"><rect width="120" height="170" rx="12" fill="#D7263D" fill-opacity=".75"/></g>')
        body = grid + rings + sketch + cards
    elif kind == "tahta":   # mıknatıslı taktik tahtası
        pw, ph = W - 160, H - 160
        board = f'<rect x="60" y="60" width="{W-120}" height="{H-120}" rx="26" fill="none" stroke="#1E3A8A" stroke-opacity=".18" stroke-width="10"/>'
        turf = f'<rect x="80" y="80" width="{pw}" height="{ph}" fill="#2ECC71" fill-opacity=".10"/>' + "".join(
            f'<rect x="80" y="{80+k*ph/10:.0f}" width="{pw}" height="{ph/20:.0f}" fill="#2ECC71" fill-opacity=".06"/>' for k in range(10))
        pucks = "".join(f'<circle cx="{80+r.uniform(.1,.9)*pw:.0f}" cy="{80+r.uniform(.06,.94)*ph:.0f}" r="22" fill="{c}" fill-opacity=".2" stroke="#1E3A8A" stroke-opacity=".18" stroke-width="3"/>'
                        for c in ["#1E3A8A"] * 6 + ["#2ECC71"] * 6)
        body = board + turf + _pitch(80, 80, pw, ph, "#FFFFFF", 5, .6) + _pitch(80, 80, pw, ph, "#1E3A8A", 2, .12) + pucks
    else:
        return ""
    return f'<svg class="bgart" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">{arrow}{body}</svg>'

THEME = {   # bağlama göre atmosfer: arka plan + vurgu rengi (+ varsa organizasyon logosu); marka çekirdeği (mavi-yeşil, retro) sabit
 "sampiyonlar": {"acc": "#0B1F5C", "logo": "sampiyonlar-ligi", "ad": "Şampiyonlar Ligi", "kupa": "kulak"},
 "avrupa": {"acc": "#F28C28", "logo": "avrupa-ligi", "ad": "Avrupa Ligi", "kupa": "uzun"}, "konferans": {"acc": "#16A34A", "logo": "konferans-ligi", "ad": "Konferans Ligi", "kupa": "ince"},
 "superlig": {"acc": "#E30A17", "logo": "super-lig", "ad": "Süper Lig", "kupa": "yildiz"}, "bayram": {"acc": "#1E3A8A"}, "yilbasi": {"acc": "#1E3A8A"}, "anma": {"acc": "#1E3A8A"}, "milli": {"acc": "#E30A17", "logo": "milli-takim", "ad": "Milli Takım"},
}
LEAGUE_LOGO = [("premier lig", "premier-league"), ("premier league", "premier-league"), ("la liga", "la-liga"), ("laliga", "la-liga"),
 ("serie a", "serie-a"), ("bundesliga", "bundesliga"), ("ligue 1", "ligue-1"), ("eredivisie", "eredivisie"), ("liga portugal", "primeira-liga"),
 ("uluslar ligi", "uluslar-ligi"), ("nations league", "uluslar-ligi"), ("fa cup", "fa-cup"), ("championship", "championship"), ("mls", "mls"),
 ("nba", "nba"), ("formula 1", "formula-1"), ("f1", "formula-1"), ("motogp", "motogp"), ("esl", "esl"), ("fide", "fide")]
def kupa_svg(kind, W, H, acc):
    """Organizasyon temasına göre arka planda büyük, soluk, genel bir kupa silueti (çizim; gerçek kupanın birebir kopyası değil)."""
    k = THEME.get(kind, {}).get("kupa")
    if not k: return ""
    w = W * .46; x = W - w - 40; y = H - w - (260 if H > 1500 else 150)
    if k == "kulak":   # iki büyük kulplu kupa
        d = (f'<path d="M{w*.28},0 h{w*.44} q0,{w*.62} -{w*.22},{w*.74} q-{w*.22},-{w*.12} -{w*.22},-{w*.74}z"/>'
             f'<path d="M{w*.28},{w*.08} q-{w*.3},{w*.02} -{w*.26},{w*.3} q{w*.04},{w*.22} {w*.3},{w*.24}" fill="none" stroke-width="{w*.05}"/>'
             f'<path d="M{w*.72},{w*.08} q{w*.3},{w*.02} {w*.26},{w*.3} q-{w*.04},{w*.22} -{w*.3},{w*.24}" fill="none" stroke-width="{w*.05}"/>')
    elif k == "uzun":  # uzun gövdeli kupa
        d = (f'<path d="M{w*.32},0 h{w*.36} l-{w*.04},{w*.5} q-{w*.06},{w*.2} -{w*.14},{w*.24} q-{w*.08},-{w*.04} -{w*.14},-{w*.24}z"/>'
             f'<rect x="{w*.44}" y="{w*.74}" width="{w*.12}" height="{w*.14}"/>')
    elif k == "ince":  # ince, uzun kadeh
        d = (f'<path d="M{w*.36},0 h{w*.28} q0,{w*.5} -{w*.14},{w*.62} q-{w*.14},-{w*.12} -{w*.14},-{w*.62}z"/>'
             f'<rect x="{w*.47}" y="{w*.62}" width="{w*.06}" height="{w*.26}"/>')
    else:              # yıldızlı kupa
        d = (f'<path d="M{w*.26},{w*.06} h{w*.48} q0,{w*.5} -{w*.24},{w*.6} q-{w*.24},-{w*.1} -{w*.24},-{w*.6}z"/>'
             f'<path d="M{w*.5},{w*.16} l{w*.04},{w*.09} {w*.1},{w*.01} -{w*.075},{w*.065} {w*.025},{w*.1} -{w*.09},-{w*.055} -{w*.09},{w*.055} {w*.025},-{w*.1} -{w*.075},-{w*.065} {w*.1},-{w*.01}z" fill="#EFE6D2"/>'
             f'<rect x="{w*.45}" y="{w*.66}" width="{w*.1}" height="{w*.22}"/>')
    base = f'<rect x="{w*.3}" y="{w*.88}" width="{w*.4}" height="{w*.1}" rx="6"/>'
    return (f'<svg class="bgart" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
            f'<g transform="translate({x:.0f},{y:.0f})" fill="{acc}" stroke="{acc}" opacity=".13">{d}{base}</g></svg>')

LEAGUE_AD = {"premier-league": "Premier Lig", "la-liga": "La Liga", "serie-a": "Serie A", "bundesliga": "Bundesliga", "ligue-1": "Ligue 1",
 "eredivisie": "Eredivisie", "primeira-liga": "Liga Portugal", "uluslar-ligi": "Uluslar Ligi", "fa-cup": "FA Cup", "championship": "Championship",
 "mls": "MLS", "nba": "NBA", "formula-1": "Formula 1", "motogp": "MotoGP", "esl": "ESL", "fide": "FIDE"}
def comp_logo(kind):
    t = THEME.get(kind, {}); f = t.get("logo")
    if not f: return ""
    for ext, mime in (("svg", "image/svg+xml"), ("png", "image/png"), ("webp", "image/webp"), ("jpg", "image/jpeg")):
        fp = os.path.join(LOGO_DIR, "comp", f + "." + ext)
        if os.path.exists(fp):
            return f'<img class="cmpl" src="data:{mime};base64,' + base64.b64encode(open(fp, "rb").read()).decode() + '" alt="">'
    return ""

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


# Takım rozetleri: arma DEĞİL; kulüp renkleriyle kodla çizilmiş kısaltma rozeti.
TEAM = {
 "Bayern": ("FCB", "#DC052D", "#FFFFFF"), "Slavia Prag": ("SLA", "#FFFFFF", "#E30613"),
 "AEK": ("AEK", "#FFD200", "#111111"), "Galatasaray": ("GS", "#A90432", "#FDB912"),
 "Barcelona": ("FCB", "#A50044", "#EDBB00"), "Man City": ("MCI", "#6CABDD", "#1C2C5B"),
 "Aston Villa": ("AVL", "#670E36", "#95BFE5"), "PSG": ("PSG", "#004170", "#FFFFFF"),
 "Man United": ("MUN", "#DA291C", "#FBE122"), "Leipzig": ("RBL", "#FFFFFF", "#DD0741"),
 "Napoli": ("NAP", "#12A0D7", "#FFFFFF"), "Club Brugge": ("BRU", "#0062B0", "#111111"),
 "Roma": ("ROM", "#8E1F2F", "#F0BC42"), "Sporting": ("SCP", "#008057", "#FFFFFF"),
 "Villarreal": ("VIL", "#FFE667", "#005187"), "Sabah": ("SAB", "#0B3D91", "#FFFFFF"),
 "Viking": ("VIK", "#003E7E", "#FFFFFF"), "Feyenoord": ("FEY", "#E2001A", "#FFFFFF"),
 "Fenerbahçe": ("FB", "#163962", "#FFED00"), "Ziraat Bankkart": ("ZRT", "#E30A17", "#FFFFFF"), "Montpellier": ("MHSC", "#1F3C88", "#F58220"), "Dubai Basketbol": ("DXB", "#111111", "#FFFFFF"), "Eczacıbaşı": ("ECZ", "#F47920", "#FFFFFF"), "VakıfBank": ("VB", "#FFD100", "#111111"), "Bauru": ("BAU", "#C8102E", "#FFFFFF"), "Osasco": ("OSA", "#1D4F91", "#FFFFFF"), "Beşiktaş": ("BJK", "#111111", "#FFFFFF"),
 "Trabzonspor": ("TS", "#7B1D3A", "#6EC1E4"),
}
LOGO_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "brand", "logos")
def _slug(t):
    tr = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return re.sub(r"[^a-z0-9]+", "-", t.translate(tr).lower()).strip("-")
LOGO_ALIAS = {"Man. United": "manchester-united", "Nott. Forest": "nottingham-forest", "Man. City": "manchester-city", "Deportivo": "deportivo-a-coru-a", "Deportivo La Coruña": "deportivo-a-coru-a", "Alavés": "deportivo-alav-s", "Deportivo Alavés": "deportivo-alav-s", "Amedspor": "amed-sk", "Amed Sportif Faaliyetler": "amed-sk", 
 "H. Beer-Sheva": "hapoel-beer-sheva", "Hapoel Beer-Sheva": "hapoel-beer-sheva",
 "Milan": "ac-milan", "Inter": "inter-milan", "Plzen": "fc-viktoria-plzen", "OFI": "ofi-crete",
 "Bayern": "bayern-munich", "Slavia Prag": "sk-slavia-prague", "AEK": "aek-athens", "Barcelona": "fc-barcelona",
 "Man City": "manchester-city", "PSG": "paris-saint-germain", "Man United": "manchester-united", "Leipzig": "rb-leipzig",
 "Napoli": "ssc-napoli", "Club Brugge": "club-brugge-kv", "Roma": "as-roma", "Sporting": "sporting-cp",
 "Villarreal": "villarreal-cf", "Viking": "viking-fk", "Feyenoord": "feyenoord-rotterdam", "Beşiktaş": "besiktas-jk",
 "Real Madrid": "real-madrid", "Arsenal": "arsenal-fc", "Liverpool": "liverpool-fc", "Inter": "inter-milan",
 "Dortmund": "borussia-dortmund", "Leverkusen": "bayer-04-leverkusen", "Atlético": "atl-tico-de-madrid", "Jablonec": "fk-jablonec",
}
NBA = {k: v for k, v in [(n.title() if n != "76ers" else n, n) for n in ["76ers","bucks","bulls","cavaliers","celtics","clippers","grizzlies","hawks","heat","hornets","jazz","kings","knicks","lakers","magic","mavericks","nets","nuggets","pacers","pelicans","pistons","raptors","rockets","spurs","suns","thunder","timberwolves","warriors","wizards"]]}
NBA["Trail Blazers"] = NBA["Blazers"] = "trailBlazers"
COUNTRY = {"Türkiye":"tr","Almanya":"de","Fransa":"fr","İngiltere":"gb-eng","İskoçya":"gb-sct","Galler":"gb-wls","Kuzey İrlanda":"gb-nir","İspanya":"es","İtalya":"it","Portekiz":"pt","Hollanda":"nl","Belçika":"be","Hırvatistan":"hr","Sırbistan":"rs","Yunanistan":"gr","Polonya":"pl","Ukrayna":"ua","Rusya":"ru","İsviçre":"ch","Avusturya":"at","Danimarka":"dk","İsveç":"se","Norveç":"no","Finlandiya":"fi","İzlanda":"is","Çekya":"cz","Slovakya":"sk","Macaristan":"hu","Romanya":"ro","Bulgaristan":"bg","Slovenya":"si","Bosna Hersek":"ba","Karadağ":"me","Arnavutluk":"al","Kosova":"xk","Kuzey Makedonya":"mk","Gürcistan":"ge","Azerbaycan":"az","Ermenistan":"am","Kazakistan":"kz","İrlanda":"ie","Brezilya":"br","Arjantin":"ar","Uruguay":"uy","Kolombiya":"co","Şili":"cl","Meksika":"mx","ABD":"us","Kanada":"ca","Japonya":"jp","Güney Kore":"kr","Çin":"cn","Avustralya":"au","Fas":"ma","Mısır":"eg","Senegal":"sn","Nijerya":"ng","Fildişi Sahili":"ci","Gana":"gh","Kamerun":"cm","Cezayir":"dz","Tunus":"tn","Suudi Arabistan":"sa","Katar":"qa","İran":"ir","Irak":"iq","İsrail":"il","Litvanya":"lt","Letonya":"lv","Estonya":"ee","Belarus":"by","Moldova":"md","Lüksemburg":"lu","Kıbrıs":"cy","Malta":"mt","Hindistan":"in","Yeni Zelanda":"nz","Güney Afrika":"za","Peru":"pe","Ekvador":"ec","Paraguay":"py","Venezuela":"ve","Küba":"cu","Dominik Cumhuriyeti":"do","Porto Riko":"pr","Tayland":"th","Endonezya":"id","Filipinler":"ph","Özbekistan":"uz","Hindistan":"in"}
ORG = {"F1": "formula-1", "Formula 1": "formula-1", "MotoGP": "motogp", "ESL": "esl", "FIDE": "fide"}
BASKET = {"Rytas": "rytas", "Rytas Vilnius": "rytas", "Efes": "anadolu-efes", "Anadolu Efes": "anadolu-efes", "Olympiakos": "olympiacos", "Olimpiakos": "olympiacos", "Panathinaikos AKTOR": "panathinaikos",
 "Kızılyıldız": "kizilyildiz", "Crvena Zvezda": "kizilyildiz", "Kızılyıldız Meridianbet": "kizilyildiz", "Partizan Mozzart Bet": "partizan", "Žalgiris": "zalgiris",
 "Monaco Basket": "monaco-basket", "Maccabi Tel Aviv": "maccabi-tel-aviv", "Virtus": "virtus-bologna", "Virtus Bologna": "virtus-bologna", "ALBA Berlin": "alba-berlin",
 "ASVEL": "asvel", "Olimpia Milano": "olimpia-milano", "EA7 Milano": "olimpia-milano", "Milano": "olimpia-milano", "Darüşşafaka": "darussafaka", "Valencia Basket": "valencia-basket",
 "Türk Telekom": "turk-telekom", "TOFAŞ": "tofas", "Tofaş": "tofas", "Reyer Venezia": "reyer-venezia", "Umana Reyer Venezia": "reyer-venezia", "Buducnost": "buducnost", "Budućnost": "buducnost"}
_LIBC = []
def _LIB_FILES():
    if not _LIBC: _LIBC.extend(sorted(f for f in os.listdir(os.path.join(LOGO_DIR, "lib")) if f.endswith(".png")))
    return _LIBC
def _lib_png(fn):
    """HD ÖNCELİĞİ (Buğra, 19 Ara: "her görsel olabildiği kadar kaliteli"): brand/logos/hd/<ad>.png (700 px) varsa lib/ (139 px) yerine o."""
    hd = os.path.join(LOGO_DIR, "hd", fn)
    fp = hd if os.path.exists(hd) else os.path.join(LOGO_DIR, "lib", fn)
    return "data:image/png;base64," + base64.b64encode(open(fp, "rb").read()).decode()
def logo_uri(team, _deep=False):
    s = _slug(team); cands = [LOGO_ALIAS.get(team), s]
    for c in cands:
        if c and (os.path.exists(os.path.join(LOGO_DIR, "lib", c + ".png")) or os.path.exists(os.path.join(LOGO_DIR, "hd", c + ".png"))):
            return _lib_png(c + ".png")
    # Kütüphanede kısa adla bulanık eşleşme: "Benfica" → sl-benfica, "Juventus" → juventus-fc (en az ek kelimeli dosya; eşitlikte belirsiz → yok)
    if s and not _deep:
        tok = set(s.split("-")); best = []
        for fn in _LIB_FILES():
            ft = fn[:-4].split("-")
            if tok <= set(ft):
                best.append((len(ft) - len(tok), fn))
        best.sort()
        if best and (len(best) == 1 or best[0][0] < best[1][0]):
            return _lib_png(best[0][1])
    # F1 takımları (Ferrari, McLaren, Haas, Alpine, Williams)
    for k in ("ferrari", "mclaren", "haas", "alpine", "williams"):
        if team and k in _slug(team) and os.path.exists(os.path.join(LOGO_DIR, "f1", k + ".svg")):
            return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(LOGO_DIR, "f1", k + ".svg"), "rb").read()).decode()
    # Organizasyonlar (MotoGP, ESL, FIDE, Formula 1…) isimle de çağrılabilir
    for k in (ORG.get(team), _slug(team or "")):
        if k and os.path.exists(os.path.join(LOGO_DIR, "comp", k + ".svg")):
            return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(LOGO_DIR, "comp", k + ".svg"), "rb").read()).decode()
    # Basketbol (EuroLeague vb.): brand/logos/basket/<slug> — takma adlarla
    bk = BASKET.get(team) or _slug(team or "")
    for ext, mime in (("png", "image/png"), ("jpg", "image/jpeg")):
        fp = os.path.join(LOGO_DIR, "basket", f"{bk}.{ext}")
        if os.path.exists(fp):
            return f"data:{mime};base64," + base64.b64encode(open(fp, "rb").read()).decode()
    # NBA takımları: takma ad (Lakers, Celtics…) ile
    nb = NBA.get(team) or NBA.get(team.split()[-1] if team else "")
    if nb and os.path.exists(os.path.join(LOGO_DIR, "nba", nb + ".png")):
        return "data:image/png;base64," + base64.b64encode(open(os.path.join(LOGO_DIR, "nba", nb + ".png"), "rb").read()).decode()
    # Milli takımlar: ülke adı → bayrak (Türkiye, Almanya, A Milli Takım, "Türkiye (K)"…)
    base = team.replace("A Milli Takım", "Türkiye").split(" (")[0].strip() if team else ""
    cc = COUNTRY.get(base)
    if cc and os.path.exists(os.path.join(LOGO_DIR, "flags", cc + ".svg")):
        return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(LOGO_DIR, "flags", cc + ".svg"), "rb").read()).decode()
    for ext, mime in (("png", "image/png"), ("svg", "image/svg+xml"), ("webp", "image/webp"), ("jpg", "image/jpeg")):
        f = os.path.join(LOGO_DIR, f"{_slug(team)}.{ext}")
        if os.path.exists(f):
            return f"data:{mime};base64," + base64.b64encode(open(f, "rb").read()).decode()
    # Çok branşlı kulüpler: "Fenerbahçe Beko", "Galatasaray MCT Technic", "Beşiktaş Fibabanka" → kulübün ana arması
    w = (team or "").split()
    if len(w) > 1 and not _deep:
        for n in range(len(w) - 1, 0, -1):
            r = logo_uri(" ".join(w[:n]), True)
            if r: return r
    return None
def badge(team):
    uri = logo_uri(team)
    if uri:   # Buğra'nın kararı (9 Aralık 2026): logo dosyası varsa her zaman kullan
        return f'<div class="bd lg"><img src="{uri}" alt=""></div>'
    code, bg, fg = TEAM.get(team, (team[:3].upper(), "#1E3A8A", "#FFFFFF"))
    return f'<div class="bd" style="background:{bg};color:{fg};border:3px solid {fg}">{esc(code)}</div>'

def goal_row(m):
    hs = " · ".join(m.get("hg", [])); as_ = " · ".join(m.get("ag", []))   # golü olmayan taraf boş kalır ("–" satırı yok)
    tr = " tr" if m.get("tr") else ""
    return (f'<div class="gm"><div class="r">{badge(m["h"])}<div class="tn">{esc(m["h"])}</div>'
            f'<div class="sc{tr}">{esc(m["s"])}</div><div class="tn a">{esc(m["a"])}</div>{badge(m["a"])}</div>'
            + ('' if not hs and not as_ else f'<div class="g"><div>{esc(hs)}</div><div>{esc(as_)}</div></div>') + '</div>')

def logolu(metin):
    """'A – B' satırında her takımın adının önüne kütüphanedeki logosu (toplu skor/program sayfaları da logolu)."""
    parca = str(metin).split(" – ")
    if len(parca) == 1:   # tek takım satırı (gelir, sıralama listeleri)
        u = logo_uri(parca[0].strip())
        return (f'<img class="rl" src="{u}" alt="">' if u else '') + esc(metin)
    if len(parca) != 2: return esc(metin)
    out = []
    for p in parca:
        u = logo_uri(p.strip())
        out.append((f'<img class="rl" src="{u}" alt="">' if u else '') + esc(p))
    return ' – '.join(out)

def vs_team(name, fs=None, logo=None):
    st = f' style="font-size:{fs}px"' if fs else ''
    uri = logo_uri(logo or name or "")   # logo: sporcu/milli için bayrak vb. (home_logo/away_logo)
    lg = f'<img class="vl" src="{uri}" alt="">' if uri else (badge(name) if name in TEAM else '')
    return f'<div class="vt">{lg}<div class="tm"{st}>{esc(name)}</div></div>'

def info_grid(info):
    return '<div class="info">' + "".join(f'<div><small>{esc(a)}</small><b>{esc(b)}</b></div>' for a, b in info) + '</div>'

def points(pts):
    return ('<div class="pts">' + "".join(f'<div>{esc(p)}</div>' for p in pts) + '</div>') if pts else ''

def slide_html(sl, i, page, total):
    t = sl.get("type"); story = t == "story" or sl.get("format") == "story"
    tall = story and sl.get("format") != "post"   # format "post": hikâye düzeni 1080x1350 karede
    W, H = 1080, (1920 if tall else 1350)
    info = sl.get("info") or []
    if t == "cover":
        def _hb(a):
            a = str(a); k = a.split(" ", 1)
            num = len(k) == 2 and re.fullmatch(r"[\d.,+%-]+", k[0]) and not k[0].endswith(".") and len(k[1]) <= 8
            return f'{esc(k[0])}<small>{esc(k[1])}</small>' if num else esc(a)
        hl = "".join(f'<div><b>{_hb(a)}</b><span>{esc(b)}</span></div>' for a, b in sl.get("highlights", []))
        body = f'<h1>{esc(sl.get("title"))}</h1><div class="sub">{esc(sl.get("subtitle"))}</div>' + (f'<div class="hl">{hl}</div>' if hl else '')
    elif t == "fixtures":
        g = "".join(fixture_item(it, gr.get("day")) for gr in sl["groups"] for it in gr["items"])
        h2 = f'<h2>{esc(sl.get("title"))}</h2>' if sl.get("title") else ''
        body = f'{h2}<div>{g}</div>' + points(sl.get("points"))
    elif t == "compact":
        g = ""
        for gr in sl["groups"]:
            g += f'<div class="day">{esc(gr["day"])}</div>'
            for r in gr["items"]:
                x = f'<span class="x">{esc(r[2])}</span>' if len(r) > 2 and r[2] else ''
                g += f'<div class="c"><span class="t">{esc(r[0])}</span><span class="n">{logolu(r[1])}</span>{x}</div>'
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{g}</div>' + points(sl.get("points"))
    elif t == "spotlight":
        body = (f'<div class="lbl" style="--c:{col(sl.get("comp"))}">{esc(sl.get("comp"))}</div>'
                f'<div class="vs">{vs_team(sl.get("home"), logo=sl.get("home_logo"))}<div class="v">VS</div>{vs_team(sl.get("away"), logo=sl.get("away_logo"))}</div>'
                + info_grid(info) + points(sl.get("points")))
    elif t == "stat":
        unit = f'<span class="unit">{esc(sl["unit"])}</span>' if sl.get("unit") else ''
        body = (f'<div class="bigw"><div class="disc"><div class="big">{esc(sl.get("number"))}</div>{unit}</div><div class="label">{esc(sl.get("label"))}</div></div>'
                + (f'<div class="p">{esc(sl.get("text"))}</div>' if sl.get("text") else '') + points(sl.get("points")))
    elif t == "list":
        rows = "".join(f'<div class="row"><div class="r">{esc(r[0])}</div><div class="n">{esc(r[1])}</div><div class="v">{esc(r[2])}</div></div>' for r in sl.get("rows", []))
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{rows}</div>' + points(sl.get("points"))
    elif t == "goals":
        h = f'<h1 style="font-size:104px">{esc(sl.get("title"))}</h1>' if sl.get("title") else ''
        body = h + "".join(goal_row(m) for m in sl["matches"]) + points(sl.get("points"))
    elif t == "ozel":   # özel gün: tarih satırı + büyük merkez öğe + başlık + tek cümle
        sh = {"milli": "#E30A17", "anma": "transparent"}.get(sl.get("bg"), "#2ECC71")
        big = f'<div class="oz-big" style="text-shadow:8px 8px 0 {sh}">{esc(sl["big"])}</div>' if sl.get("big") else ''
        if sl.get("motif") == "yildiz":   # bayram merkez motifi: iç içe sekiz köşeli yıldız (geometrik süsleme)
            import math
            def poly(r, ri, rot=0):
                return " ".join(f"{160 + (r if k % 2 == 0 else ri)*math.cos(math.pi/8*k + rot):.1f},{160 + (r if k % 2 == 0 else ri)*math.sin(math.pi/8*k + rot):.1f}" for k in range(16))
            big = ('<svg class="oz-motif" width="320" height="320" viewBox="0 0 320 320">'
                   f'<polygon points="{poly(150, 104)}" fill="#2ECC71" stroke="#1E3A8A" stroke-width="8" transform="translate(10 10)" opacity=".9"/>'
                   f'<polygon points="{poly(150, 104)}" fill="#EFE6D2" stroke="#1E3A8A" stroke-width="8"/>'
                   f'<polygon points="{poly(96, 66, math.pi/16)}" fill="none" stroke="#2ECC71" stroke-width="6"/>'
                   '<circle cx="160" cy="160" r="30" fill="#1E3A8A"/></svg>')
        bl = f'<div class="oz-bl">{esc(sl["big_label"])}</div>' if sl.get("big_label") else ''
        body = (f'<div class="oz">{('<div class="oz-date">' + esc(sl["date"]) + '</div>') if sl.get("date") else ""}{big}{bl}'
                f'<h1 class="oz-t"{" style=text-shadow:none" if sl.get("bg") == "anma" else ""}>{esc(sl.get("title"))}</h1>'
                + (f'<div class="oz-line" style="background:{sh if sh != "transparent" else "#1E3A8A"}"></div><div class="oz-p">{esc(sl["text"])}</div>' if sl.get("text") else '') + '</div>')
    elif t == "text":
        body = f'<h2>{esc(sl.get("title"))}</h2><div class="p">{esc(sl.get("text"))}</div>'
    elif story:
        parts = f'<h1 style="font-size:112px">{esc(sl.get("title"))}</h1>' if sl.get("title") else ''
        if sl.get("logo_team"):   # haberin kulübü/kurumu: başlığın üstünde resmi logo (logolar her zaman)
            _u = logo_uri(sl["logo_team"])
            if _u: parts = f'<img class="st-logo" src="{_u}" alt="">' + parts
        if sl.get("home") and sl.get("score") and "-" in str(sl["score"]):
            # SKORBORD: başlıktan ayrışan kart — takım satırları (logo + ad + skor), kazanan vurgulu, kaybeden soluk
            hs, as_ = [x.strip() for x in str(sl["score"]).split("-", 1)]
            try: win = "h" if float(hs) > float(as_) else ("a" if float(as_) > float(hs) else "")
            except ValueError: win = ""
            def row(name, sc, side):
                uri = logo_uri(sl.get("home_logo" if side == "h" else "away_logo") or name or "")
                lg = f'<img src="{uri}" alt="">' if uri else badge(name)
                cls = "w" if win == side else ("l" if win else "")
                gl = sl.get("home_goals" if side == "h" else "away_goals") or []
                gtxt = f'<div class="sbg">{esc(", ".join(gl))}</div>' if gl else ''
                return f'<div class="sbr {cls}"><div class="sbl">{lg}</div><div class="sbn">{esc(name)}{gtxt}</div><div class="sbs">{esc(sc)}</div></div>'
            lbl = f'<div class="sbh">{esc(sl.get("comp"))}</div>' if sl.get("comp") else ''
            parts += f'<div class="sb">{lbl}{row(sl["home"], hs, "h")}{row(sl["away"], as_, "a")}</div>'
        elif sl.get("home"):
            parts += ((f'<div class="lbl" style="--c:{col(sl.get("comp"))};margin-top:30px">{esc(sl.get("comp"))}</div>' if not sl.get("kicker") else '') +
                      f'<div class="vs">{vs_team(sl["home"], 104)}<div class="v">VS</div>{vs_team(sl["away"], 104)}</div>')
        if sl.get("periods"):   # çeyrek / set / devre skorları: [etiket, ev, dep]
            cells = "".join(f'<div class="pc"><small>{esc(a)}</small><b>{esc(b)}-{esc(c)}</b></div>' for a, b, c in sl["periods"])
            parts += f'<div class="per">{cells}</div>'
        if sl.get("number"):
            # Sayı birimiyle birlikte okunur: "35" + "GOL" yan yana; alttaki cümle kendi başına tam cümle olmalı.
            lab = f'<div class="label" style="font-size:96px;line-height:1.05">{esc(sl["label"])}</div>' if sl.get("label") else ''
            parts += (f'<div class="bigw" style="margin-top:40px"><div class="disc" style="width:340px;height:340px;flex:none"><div class="big" style="font-size:220px">{esc(sl["number"])}</div></div>{lab}</div>')
        if sl.get("text"):
            parts += f'<div class="note-card">{esc(sl["text"])}</div>'
        if sl.get("items"):
            parts += '<div style="margin-top:36px">' + "".join(fixture_item(it) for it in sl["items"]) + '</div>'
        if info:
            parts += '<div style="margin-top:48px">' + info_grid(info) + '</div>'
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
    css = CSS % {"W": W, "H": H, "PT": 250 if tall else 110, "PB": 250 if tall else 100,
                 "IC": min(max(len(info), 1), 3), "SH": 70 if not story else 60, "DS": 420, "BF": 300}
    bgk = sl.get("bg", BG_DEFAULT)
    if bgk == "auto":
        _t = " ".join(str(sl.get(k, "")) for k in ("comp", "kicker", "tag", "title")).lower()
        # UEFA / Süper Lig temaları yalnızca FUTBOL içeriğinde (CEV, BCL, EuroLeague vb. "Şampiyonlar Ligi" adını taşısa da futbol değil)
        _sp = str(sl.get("sport") or "").lower()
        if (_sp and _sp != "futbol") or any(w in _t for w in ("cev", "basketbol", "voleybol", "fiba", "bcl", "euroleague", "eurocup")): _t = ""
        if any(w in _t for w in ("şl", "şampiyonlar ligi", "champions")): bgk = "sampiyonlar"
        elif "avrupa ligi" in _t or "europa" in _t: bgk = "avrupa"
        elif "konferans" in _t: bgk = "konferans"
        elif "süper lig" in _t or "trendyol" in _t: bgk = "superlig"
        elif "milli" in _t or "a milli" in _t or "euro 2028" in _t or "dünya kupası" in _t: bgk = "milli"
    if bgk == "auto":
        sp = spor_tahmin(sl)
        bgk = sp if sp != "futbol" else BG_KINDS[(sum(map(ord, sl.get("name") or str(i))) + i) % 3]
    th = THEME.get(bgk, {}); acc = th.get("acc")
    if th.get("ad") and not sl.get("tag_sabit"):   # sağ üst etiket: organizasyonun adı ("Gece", "Sonuç" gibi genel etiketler değil)
        tag = f'<span class="tag">{esc(th["ad"])}</span>'
    if acc and kicker:
        kicker = kicker.replace('<div class="kicker">', f'<div class="kicker" style="background:{acc};box-shadow:5px 5px 0 #1E3A8A">', 1)
    accbar = (f'<div class="accbar" style="top:{(150 if tall else 0)+30}px;background:{acc}"></div>'
              f'<div class="accbar" style="bottom:{(150 if tall else 0)+30}px;background:{acc}"></div>') if acc else ''
    clogo = comp_logo(bgk)
    if not clogo:   # tema olmayan ligler: adı geçiyorsa resmi lig logosu yine başlık satırına
        _tt = " ".join(str(sl.get(k, "")) for k in ("comp", "kicker", "tag")).lower()
        for key, fn in LEAGUE_LOGO:
            if key in _tt:
                fp = os.path.join(LOGO_DIR, "comp", fn + ".svg")
                if os.path.exists(fp):
                    clogo = '<img class="cmpl" src="data:image/svg+xml;base64,' + base64.b64encode(open(fp, "rb").read()).decode() + '" alt="">'
                if not sl.get("tag_sabit"):
                    tag = f'<span class="tag">{esc(LEAGUE_AD.get(fn, key.title()))}</span>'
                break
    stripes = accbar + arka_plan(bgk, W, H, (sl.get("name") or "") + str(i)) + (kupa_svg(bgk, W, H, acc) if acc else "") + (f'<div class="stripes" style="top:{150 if tall else 0}px"></div>'
               f'<div class="stripes" style="bottom:{150 if tall else 0}px"></div>')
    doc = (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>{stripes}'
           f'<div class="wrap{" st" if tall else ""}"><div class="hd">{MARK.format(s=54, id=i)}<span class="brand">FORKAS ARENA</span>{tag}{clogo}</div>'
           f'{kicker}<div class="main{" mid" if t in ("stat","story","ozel") else ""}">{body}</div>'
           f'<div class="ft"><span class="src">{src}</span>{pg}</div></div></body></html>')
    return W, H, doc

FIT_JS = """() => {
  // Başlıkları önce tek satıra sığdır; olmuyorsa en fazla 2 satır.
  const lines = el => Math.round(el.getBoundingClientRect().height / (parseFloat(getComputedStyle(el).lineHeight) || 1));
  for (const el of document.querySelectorAll('h1, h2, .vs .tm, .label')) {
    const base = parseFloat(getComputedStyle(el).fontSize), min = base * 0.62;
    let size = base;
    while (lines(el) > 1 && size > min) { size -= 2; el.style.fontSize = size + 'px'; }
    if (lines(el) > 1) {           // tek satıra sığmadı: 2 satırda en büyük boyut
      size = base; el.style.fontSize = size + 'px';
      while (lines(el) > 2 && size > min) { size -= 2; el.style.fontSize = size + 'px'; }
    }
  }
}"""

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
  // FERAHLIK STANDARDI (9 Aralık 2026): içerik bloğunun altında en az %(AIR)s px nefes payı kalmalı; kalmıyorsa metin/satır azaltılır, aralık daraltılmaz.
  const kids = [...main.children]; if (kids.length && main.classList.contains('mid')) {
    const used = kids[kids.length-1].getBoundingClientRect().bottom - kids[0].getBoundingClientRect().top;
    const air = main.getBoundingClientRect().height - used;
    if (air < %(AIR)s && !(main.scrollHeight > main.clientHeight + 2)) out.push('sıkışık: nefes payı ' + Math.round(air) + ' px (< %(AIR)s) – bir satır/öğe çıkar');
  }
  if (free > main.clientHeight * lim) out.push('sayfanın büyük kısmı boş (' + Math.round(free) + ' px) – içeriği büyüt ya da ekle');
  return out;
}"""

def render(spec_path, out_dir):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    spec = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    slides = spec["slides"]
    ispost = lambda s: (s.get("type") != "story" and s.get("format") != "story") or s.get("format") == "post"
    posts = [s for s in slides if ispost(s)]
    total = len(posts) if len(posts) > 1 else 0
    outs, warns = [], []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg_no = 0
        for i, sl in enumerate(slides, 1):
            if ispost(sl): pg_no += 1
            W, H, doc = slide_html(sl, i, pg_no, total)
            page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            page.set_content(doc); page.wait_for_timeout(150); page.evaluate(FIT_JS)
            name = sl.get("name") or f"{i:02d}"
            for w in page.evaluate(CHECK_JS.replace("%(AIR)s", "140" if H > 1500 else "90")): warns.append(f"UYARI {name}: {w}")
            png = os.path.join(out_dir, name + ".png"); page.screenshot(path=png); page.close()
            jpg = os.path.join(out_dir, name + ".jpg")
            Image.open(png).convert("RGB").save(jpg, quality=92)
            outs.append(jpg)
        b.close()
    print("\n".join(outs + warns))

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
