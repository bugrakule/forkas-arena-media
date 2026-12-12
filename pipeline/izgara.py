"""Forkas Arena ızgara köşeleri — her köşe ayrı bir tasarım akımı.
  ARENA BÜLTEN (mavi)  : Neoklasik — alınlık, İon sütunları, meander bordürü, defne çelengi, Roma rakamları
  DEV EKRAN    (beyaz) : İsviçre / Uluslararası Tipografik Stil — ızgara, dev grotesk rakam, ince çizgiler
  PERDE ARKASI (yeşil) : Art Deco — güneş ışınları, basamaklı çerçeve, yelpaze köşeler, geometrik büyük harf
Kullanım: python3 pipeline/izgara.py <spec.json> <çıktı_klasörü>
spec: {"kose": "bulten", "pages": [{"type":"cover","roma_tarih","home","away","score","home_goals","away_goals","comp","today"},
                                   {"type":"results","title","sub","groups":[{"comp","rows":[[ev,skor,dep]]}]},
                                   {"type":"program","title","sub","rows":[[saat,ev,dep,kanal]]}]}
      {"kose": "ekran",  "pages": [{"type":"cover","number","unit","line","meta","no","source"}]}
      {"kose": "perde",  "pages": [{"type":"cover","number","line","footer","source"},
                                   {"type":"facts","title","kicker","items":[[etiket, metin]],"source"}]}
"""
import base64, json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import render as RN
from playwright.sync_api import sync_playwright

R = pathlib.Path(__file__).resolve().parent.parent
BL, GR, PA, NV, INK = "#1E3A8A", "#2ECC71", "#EFE6D2", "#0B1D2A", "#2B2B2B"
LOGO = "data:image/svg+xml;base64," + base64.b64encode((R / "brand/logo.svg").read_bytes()).decode()

# ---------------- ARENA BÜLTEN: Neoklasik (v2 — dokulu, rafine) ----------------
import math
MR = "#F3EEE4"; INKB = "#14295F"; GOLDL = "#2ECC71"
def roma(n):
    v = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    s = ""
    for a, r in v:
        while n >= a: s += r; n -= a
    return s

DEFS = f"""<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .07 0"/></filter>
<filter id="marble" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="turbulence" baseFrequency=".0028 .0085" numOctaves="6" seed="17" result="n"/>
 <feColorMatrix in="n" type="luminanceToAlpha" result="l"/>
 <feComponentTransfer in="l"><feFuncA type="table" tableValues="0 .55 .08 0 0 0 0 0 0 0 0 0 0 0"/></feComponentTransfer>
 <feColorMatrix values="0 0 0 0 .45  0 0 0 0 .47  0 0 0 0 .55  0 0 0 1 0"/></filter>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#000" flood-opacity=".45"/></filter>
<radialGradient id="vig" cx="50%" cy="42%" r="75%"><stop offset="0" stop-color="#2B4DA6"/><stop offset=".6" stop-color="{BL}"/><stop offset="1" stop-color="#0E1D4A"/></radialGradient>
<linearGradient id="colg" x1="0" x2="1"><stop offset="0" stop-color="#2A4AA0"/><stop offset=".35" stop-color="#3A5CB8"/><stop offset=".7" stop-color="#23408F"/><stop offset="1" stop-color="#172F70"/></linearGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4FE08C"/><stop offset="1" stop-color="#1E9E57"/></linearGradient>
<linearGradient id="tab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF8F2"/><stop offset="1" stop-color="#ECE4D4"/></linearGradient>
</defs>"""

def column(x, y, h, w=58):
    # tonlu, ışık-gölgeli İon sütunu (zemin üzerinde kabartma)
    fl = "".join(f'<rect x="{x+6+k*(w-12)/6:.1f}" y="{y+46}" width="{(w-12)/12:.1f}" height="{h-96}" fill="#0F2366" opacity=".35"/>' for k in range(6))
    vol = lambda cx: (f'<circle cx="{cx}" cy="{y+26}" r="12" fill="none" stroke="#3A5CB8" stroke-width="4"/>'
                      f'<circle cx="{cx}" cy="{y+26}" r="5" fill="#3A5CB8"/>')
    return (f'<g opacity=".9"><rect x="{x-16}" y="{y}" width="{w+32}" height="12" fill="#3A5CB8"/>'
            f'<path d="M{x-14} {y+12} H{x+w+14} Q{x+w+14} {y+40} {x+w/2} {y+40} Q{x-14} {y+40} {x-14} {y+12}Z" fill="#2E50AA"/>'
            f'{vol(x-6)}{vol(x+w+6)}<rect x="{x}" y="{y+40}" width="{w}" height="{h-84}" fill="url(#colg)"/>{fl}'
            f'<rect x="{x-8}" y="{y+h-44}" width="{w+16}" height="12" fill="#3A5CB8"/><rect x="{x-14}" y="{y+h-32}" width="{w+28}" height="10" fill="#2E50AA"/>'
            f'<rect x="{x-20}" y="{y+h-22}" width="{w+40}" height="22" fill="#3A5CB8"/></g>')

def branch(cx, cy, r, a0, a1, side):
    out = []
    steps = 19
    pts = [(cx + r*math.cos(math.radians(a0 + (a1-a0)*t/steps)), cy + r*math.sin(math.radians(a0 + (a1-a0)*t/steps))) for t in range(steps+1)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="#1B8A4C" stroke-width="3"/>')
    for t in range(1, steps+1):
        x, y = pts[t]; ang = a0 + (a1-a0)*t/steps
        size = 1 - t/steps*.45
        for s in (-1, 1):
            rot = ang + 90*side + s*38*side + (0 if side > 0 else 180)
            L = 34*size; W = 11*size
            out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
                       f'<path d="M0 0 Q{L*.5:.1f} {-W:.1f} {L:.1f} 0 Q{L*.5:.1f} {W:.1f} 0 0Z" fill="url(#leaf)" stroke="#167A43" stroke-width="1"/>'
                       f'<line x1="2" y1="0" x2="{L*.85:.1f}" y2="0" stroke="#127038" stroke-width="1"/></g>')
        if t % 4 == 2:
            out.append(f'<circle cx="{x + 8*math.cos(math.radians(ang)):.1f}" cy="{y + 8*math.sin(math.radians(ang)):.1f}" r="4" fill="#14295F"/>')
    return "".join(out)

def wreath(cx, cy, r):
    return (branch(cx, cy, r, 110, 250, 1) + branch(cx, cy, r, 70, -70, -1) +
            f'<path d="M{cx} {cy+r} C{cx-22} {cy+r-18} {cx-40} {cy+r-2} {cx-20} {cy+r+8} Z" fill="{BL}"/>'
            f'<path d="M{cx} {cy+r} C{cx+22} {cy+r-18} {cx+40} {cy+r-2} {cx+20} {cy+r+8} Z" fill="{BL}"/>'
            f'<path d="M{cx-3} {cy+r+2} L{cx-24} {cy+r+44} L{cx-14} {cy+r+38} L{cx-8} {cy+r+48} Z" fill="{BL}"/>'
            f'<path d="M{cx+3} {cy+r+2} L{cx+24} {cy+r+44} L{cx+14} {cy+r+38} L{cx+8} {cy+r+48} Z" fill="{BL}"/>'
            f'<circle cx="{cx}" cy="{cy+r+1}" r="6" fill="{BL}"/>')

def tablet(x, y, w, h):
    # alınlıklı mermer tablet: gölge + mermer + iç çift çizgi
    ped = 70
    shape = f"M{x} {y+ped} L{x+w/2} {y} L{x+w} {y+ped} V{y+h} H{x} Z"
    inner = f"M{x+26} {y+ped+14} L{x+w/2} {y+30} L{x+w-26} {y+ped+14} V{y+h-26} H{x+26} Z"
    return (f'<clipPath id="tc"><path d="{shape}"/></clipPath><path d="{shape}" fill="url(#tab)" filter="url(#shadow)"/>'
            f'<g clip-path="url(#tc)"><rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#marble)" opacity=".75"/></g>'
            f'<path d="{inner}" fill="none" stroke="{INKB}" stroke-width="2.2"/>'
            f'<path d="M{x+36} {y+ped+22} L{x+w/2} {y+42} L{x+w-36} {y+ped+22} V{y+h-36} H{x+36} Z" fill="none" stroke="{INKB}" stroke-width=".9"/>'
            f'<circle cx="{x+w/2}" cy="{y+ped-4}" r="7" fill="{GOLDL}" stroke="{INKB}" stroke-width="2"/>')

NEO_CSS = f"""*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{BL};font-family:'TeX Gyre Pagella',Cardo,serif;color:{INKB}}}
svg.bg{{position:absolute;inset:0}}
.cap{{text-transform:uppercase}}
.eng{{text-shadow:0 1px 0 rgba(255,255,255,.9),0 -1px 0 rgba(20,41,95,.25)}}
.brand{{position:absolute;top:58px;left:0;right:0;text-align:center;font-size:19px;letter-spacing:.5em;color:{MR}}}
.brand img{{width:40px;height:40px;border-radius:50%;vertical-align:middle;margin-right:14px;box-shadow:0 0 0 2px {MR}}}
.k1{{position:absolute;top:262px;left:0;right:0;text-align:center;font-size:19px;letter-spacing:.46em}}
.ttl{{position:absolute;top:300px;left:0;right:0;text-align:center;font-weight:700;font-size:78px;letter-spacing:.14em;line-height:1}}
.rule{{position:absolute;left:340px;right:340px;height:1px;background:{INKB}}}
.rule:after{{content:"";position:absolute;left:50%;top:-5px;width:9px;height:9px;margin-left:-5px;background:{GOLDL};transform:rotate(45deg);outline:1.5px solid {INKB}}}
.k2{{position:absolute;top:416px;left:0;right:0;text-align:center;font-style:italic;font-size:26px;letter-spacing:.06em}}
.lg{{object-fit:contain;background:#fff;border-radius:50%;box-shadow:0 0 0 1.5px {INKB},0 0 0 7px #fff,0 0 0 8.5px {INKB},0 8px 18px rgba(20,41,95,.25)}}
.ft{{position:absolute;left:100px;right:100px;bottom:50px;display:flex;font-size:19px;letter-spacing:.06em;color:{MR}}}
.ft .s{{font-style:italic;opacity:.85}}.ft .n{{margin-left:auto;letter-spacing:.34em}}
"""

def logo_img(team, s):
    u = RN.logo_uri(team)
    return f'<img class=lg style="width:{s}px;height:{s}px;padding:{int(s*.12)}px" src="{u}">' if u else f'<span class="lg cap" style="width:{s}px;height:{s}px;display:inline-flex;align-items:center;justify-content:center;font-size:20px">{team[:3]}</span>'

def neo_page(body, css, svg, p, i, n, k2):
    nav = (f'{roma(i+1)} · {roma(n)}' + ('&nbsp;&nbsp;&nbsp;KAYDIR →' if i < n - 1 else '')) if n > 1 else ''
    return (f'<!doctype html><html lang=tr><head><meta charset=utf-8><style>{NEO_CSS}{css}</style></head><body>'
            f'<svg class=bg width=1080 height=1350>{DEFS}<rect width="1080" height="1350" fill="url(#vig)"/>'
            f'{column(34, 300, 900)}{column(988, 300, 900)}'
            f'{tablet(110, 150, 860, 1090)}{svg}<rect width="1080" height="1350" filter="url(#grain)"/></svg>'
            f'<div class="brand cap"><img src="{LOGO}">Forkas Arena</div>'
            f'<div class="k1 cap">{p.get("roma_tarih","")}</div>'
            f'<div class="ttl cap eng">{p.get("title","Arena Bülten")}</div>'
            f'<div class=rule style="top:396px"></div><div class=k2>{k2}</div>{body}'
            f'<div class=ft><span class=s>{("Kaynak: " + p["source"]) if p.get("source") else ""}</span><span class="n cap">{nav}</span></div></body></html>')

def neo_cover(p, i, n):
    hs, as_ = [x.strip() for x in p["score"].split("-")]
    gl = lambda g: ", ".join(g) if g else "&nbsp;"
    body = (f'<div class="side l">{logo_img(p["home"], 112)}<div class="nm cap">{p["home"]}</div><div class=gl>{gl(p.get("home_goals"))}</div></div>'
            f'<div class="side r">{logo_img(p["away"], 112)}<div class="nm cap">{p["away"]}</div><div class=gl>{gl(p.get("away_goals"))}</div></div>'
            f'<div class="sc eng">{hs}<i>·</i>{as_}</div><div class="cmp cap">{p.get("comp","")}</div>'
            f'<div class=rule style="top:944px"></div>'
            f'<div class="tdk cap">Bugün</div><div class="tdy eng">{p["today"]}</div>')
    css = f""".side{{position:absolute;top:530px;width:220px;text-align:center}}.side.l{{left:140px}}.side.r{{right:140px}}
.nm{{font-weight:700;font-size:22px;letter-spacing:.12em;margin-top:24px}}
.gl{{font-style:italic;font-size:20px;line-height:1.4;margin-top:8px;color:#35508F}}
.sc{{position:absolute;top:574px;left:0;right:0;text-align:center;font-weight:700;font-size:132px;line-height:1;letter-spacing:.02em}}
.sc i{{font-style:normal;color:{GOLDL};margin:0 14px;text-shadow:none}}
.cmp{{position:absolute;top:842px;left:0;right:0;text-align:center;font-size:18px;letter-spacing:.42em}}
.tdk{{position:absolute;top:972px;left:0;right:0;text-align:center;font-size:18px;letter-spacing:.5em;color:#35508F}}
.tdy{{position:absolute;top:1010px;left:0;right:0;text-align:center;font-style:italic;font-size:40px}}"""
    return neo_page(body, css, wreath(540, 640, 150), p, i, n, p.get("k2", "Dünün sonuçları, bugünün maçları"))

def neo_results(p, i, n):
    rows = ""
    for gr in p["groups"]:
        rows += f'<div class="gh cap">{gr["comp"]}</div>'
        for r in gr["rows"]:
            h, s, a = r[:3]
            rows += (f'<div class=r><span class="t cap">{h}</span>{logo_img(h, 62)}<span class="s eng">{s.replace("-", "–")}</span>{logo_img(a, 62)}<span class="t cap ar">{a}</span></div>')
    css = f""".lst{{position:absolute;top:470px;bottom:190px;left:180px;right:180px;display:flex;flex-direction:column;justify-content:center}}
.gh{{text-align:center;font-size:18px;letter-spacing:.5em;margin:26px 0 10px;color:#35508F}}.gh:first-child{{margin-top:0}}
.r{{display:flex;align-items:center;gap:18px;padding:18px 0;border-top:1px solid rgba(20,41,95,.35)}}
.r .t{{flex:1;font-weight:700;font-size:23px;letter-spacing:.08em;line-height:1.2;text-align:right}}.r .ar{{text-align:left}}
.r .s{{width:126px;text-align:center;font-weight:700;font-size:52px}}"""
    return neo_page(f'<div class=lst>{rows}</div>', css, "", p, i, n, p.get("k2", "Sonuçlar"))

def neo_program(p, i, n):
    rows = "".join(f'<div class=r><div class="h eng">{t}</div><div class=tm>{logo_img(h, 70)}<span class=cap>{h}</span><em>karşı</em><span class=cap>{a}</span>{logo_img(a, 70)}</div><div class=ch>{c}</div></div>'
                   for t, h, a, c in p["rows"])
    css = f""".lst{{position:absolute;top:470px;bottom:190px;left:180px;right:180px;display:flex;flex-direction:column;justify-content:center}}
.r{{text-align:center;padding:44px 0;border-top:1px solid rgba(20,41,95,.35)}}.r:first-child{{border:0}}
.h{{font-weight:700;font-size:92px;line-height:1}}
.tm{{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:24px;font-weight:700;font-size:25px;letter-spacing:.1em}}
.tm em{{font-weight:400;font-size:20px;letter-spacing:0;color:#35508F}}
.ch{{font-style:italic;font-size:25px;color:#35508F;margin-top:16px}}"""
    return neo_page(f'<div class=lst>{rows}</div>', css, "", p, i, n, p.get("k2", "Program"))

NEO = {"cover": neo_cover, "results": neo_results, "program": neo_program}

# ---------------- DEV EKRAN: İsviçre stili ----------------
def ekran(p, i, n):
    cols = "".join(f'<i style="left:{80 + k * 80}px"></i>' for k in range(12))
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:#FFFFFF;color:{BL};font-family:Inter,sans-serif}}
.grid i{{position:absolute;top:0;bottom:0;width:1px;background:rgba(30,58,138,.07)}}
.rule{{position:absolute;left:80px;right:80px;height:4px;background:{BL}}}
.hd{{position:absolute;top:70px;left:80px;right:80px;display:flex;align-items:flex-start}}
.hd .t{{font-family:'Inter Display';font-weight:900;font-size:112px;line-height:.9;letter-spacing:-.045em}}
.hd .m{{margin-left:auto;text-align:right;font-weight:600;font-size:22px;line-height:1.35;letter-spacing:.02em;padding-top:10px}}
.hd .m img{{width:56px;height:56px;border-radius:50%;margin-bottom:10px}}
.sq{{position:absolute;left:520px;top:350px;width:460px;height:460px;background:{GR};border-radius:50%}}
.num{{position:absolute;left:62px;top:300px;font-family:'Inter Display';font-weight:900;font-size:600px;line-height:.82;letter-spacing:-.07em;color:{BL};z-index:2}}
.unit{{position:absolute;left:640px;top:820px;font-family:'Inter Display';font-weight:800;font-size:58px;line-height:.98;letter-spacing:-.02em;text-transform:uppercase}}
.line{{position:absolute;left:80px;top:1010px;width:560px;font-weight:500;font-size:40px;line-height:1.32;letter-spacing:-.01em;color:#111}}
.meta{{position:absolute;left:640px;top:1010px;right:80px;font-weight:600;font-size:22px;line-height:1.5;letter-spacing:.04em;text-transform:uppercase;color:{BL}}}
.ft{{position:absolute;left:80px;right:80px;bottom:56px;display:flex;font-weight:600;font-size:22px;letter-spacing:.04em}}
.ft span:last-child{{margin-left:auto}}
</style></head><body><div class=grid>{cols}</div>
<div class=hd><div class=t>DEV<br>EKRAN</div><div class=m><img src="{LOGO}"><br>FORKAS ARENA<br>GÜNÜN RAKAMI · NO. {p.get('no','001')}</div></div>
<div class=rule style="top:300px"></div>
<div class=sq></div><div class=num>{p['number']}</div>
<div class=unit>{p['unit'].replace(' ', '<br>', 1)}</div>
<div class=rule style="top:980px"></div>
<div class=line>{p['line']}</div><div class=meta>{p.get('meta','')}</div>
<div class=rule style="bottom:110px"></div>
<div class=ft><span>Kaynak: {p.get('source','')}</span><span>KAYDET · PAYLAŞ</span></div>
</body></html>"""

# ---------------- PERDE ARKASI: Art Deco ----------------
DK = GR; DD = "#1FA85A"   # zemin yeşili ve ışın tonu
def sunburst(cx, cy, n=36, r=1600):
    out = []
    for k in range(0, n, 2):
        a1 = math.pi * k / n; a2 = math.pi * (k + 1) / n
        out.append(f'<polygon points="{cx},{cy} {cx + r*math.cos(math.pi+a1):.0f},{cy + r*math.sin(math.pi+a1):.0f} {cx + r*math.cos(math.pi+a2):.0f},{cy + r*math.sin(math.pi+a2):.0f}" fill="{DD}"/>')
    return "".join(out)

def fan(x, y, rot):
    arcs = "".join(f'<path d="M0 0 L{r} 0 A{r} {r} 0 0 1 0 {r} Z" fill="none" stroke="{BL}" stroke-width="5"/>' for r in (40, 70, 100))
    rays = "".join(f'<line x1="0" y1="0" x2="{100*math.cos(a):.1f}" y2="{100*math.sin(a):.1f}" stroke="{BL}" stroke-width="4"/>' for a in [math.pi/2*k/6 for k in range(1, 6)])
    return f'<g transform="translate({x} {y}) rotate({rot})">{arcs}{rays}</g>'

def deco_frame(x, y, w, h, s=26):
    def pts(o):
        return (f"{x+s+o},{y+o} {x+w-s-o},{y+o} {x+w-s-o},{y+s+o} {x+w-o},{y+s+o} {x+w-o},{y+h-s-o} {x+w-s-o},{y+h-s-o} "
                f"{x+w-s-o},{y+h-o} {x+s+o},{y+h-o} {x+s+o},{y+h-s-o} {x+o},{y+h-s-o} {x+o},{y+s+o} {x+s+o},{y+s+o}")
    return (f'<polygon points="{pts(0)}" fill="{PA}" stroke="{BL}" stroke-width="8"/>'
            f'<polygon points="{pts(16)}" fill="none" stroke="{BL}" stroke-width="3"/>')

def deco_page(inner, svg_extra, p, i, n):
    dots = "".join(f'<span class="{"on" if k == i else ""}">◆</span>' for k in range(n)) if n > 1 else ""
    kay = "<b>KAYDIR →</b>" if n > 1 and i < n - 1 else ""
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{DK};color:{BL};font-family:'TeX Gyre Adventor',sans-serif}}
svg.bg{{position:absolute;inset:0}}
.hd{{position:absolute;top:66px;left:0;right:0;text-align:center}}
.hd img{{width:56px;height:56px;border-radius:50%;border:3px solid {BL};vertical-align:middle}}
.hd .b{{font-weight:700;font-size:22px;letter-spacing:.4em;vertical-align:middle;margin-left:12px}}
.ttl{{position:absolute;top:150px;left:0;right:0;text-align:center;font-weight:700;font-size:96px;letter-spacing:.12em;line-height:1;
 color:{PA};-webkit-text-stroke:3px {BL};text-shadow:6px 6px 0 {BL}}}
.sub{{position:absolute;top:272px;left:0;right:0;text-align:center;font-weight:700;font-size:24px;letter-spacing:.5em;color:{BL}}}
.sub:before,.sub:after{{content:"";display:inline-block;width:90px;height:4px;background:{BL};vertical-align:middle;margin:0 22px}}
.ft{{position:absolute;left:90px;right:90px;bottom:56px;display:flex;align-items:center;font-size:22px;letter-spacing:.08em;font-weight:700}}
.ft .s{{font-family:Bitter,serif;font-weight:600;letter-spacing:0;font-size:24px}}
.ft .n{{margin-left:auto;display:flex;gap:10px;align-items:center}}.ft .n span{{opacity:.35}}.ft .n span.on{{opacity:1}}
{inner[1]}
</style></head><body><svg class=bg width=1080 height=1350>{sunburst(540, 1350)}{svg_extra}
{fan(40, 40, 0)}{fan(1040, 40, 90)}</svg>
<div class=hd><img src="{LOGO}"><span class=b>FORKAS ARENA</span></div>
<div class=ttl>{p.get('_ttl','PERDE ARKASI')}</div><div class=sub>{p.get('_sub','BİLİYOR MUYDUN?')}</div>
{inner[0]}
<div class=ft><span class=s>{('Kaynak: ' + p['source']) if p.get('source') else ''}</span><span class=n>{dots}{kay}</span></div></body></html>"""

def perde_cover(p, i, n):
    frame = deco_frame(130, 380, 820, 760)
    chev = f'<polyline points="470,1095 540,1120 610,1095" fill="none" stroke="{BL}" stroke-width="5"/>'
    inner = (f"""<div class=yr>{p['number']}</div><div class=dv>◆ ◆ ◆</div><div class=t>{p['line']}</div><div class=fo>{p.get('footer','')}</div>""",
             f""".yr{{position:absolute;top:440px;left:0;right:0;text-align:center;font-weight:700;font-size:250px;line-height:1;letter-spacing:.02em;color:{BL};text-shadow:7px 7px 0 {GR}}}
.dv{{position:absolute;top:730px;left:0;right:0;text-align:center;font-size:26px;letter-spacing:.6em;color:{BL}}}
.t{{position:absolute;top:790px;left:210px;right:210px;text-align:center;font-family:Bitter,serif;font-weight:700;font-size:44px;line-height:1.42;color:{INK}}}
.fo{{position:absolute;top:1020px;left:140px;right:140px;text-align:center;font-weight:700;font-size:24px;letter-spacing:.32em;color:{BL}}}""")
    return deco_page(inner, frame + chev, p, i, n)

def perde_facts(p, i, n):
    frame = deco_frame(90, 400, 900, 790)
    rows = "".join(f'<div class=it><span class=k>{k}</span><span class=v>{v}</span></div>' for k, v in p["items"])
    q = dict(p, _ttl=p["title"], _sub=p.get("kicker", ""))
    inner = (f'<div class=lst>{rows}</div>',
             f""".ttl{{font-size:84px}}.sub{{font-size:22px;letter-spacing:.32em}}.sub:before,.sub:after{{width:50px}}
.lst{{position:absolute;top:450px;left:150px;right:150px}}
.it{{display:flex;align-items:center;gap:30px;padding:24px 0;border-bottom:3px solid {BL}}}.it:last-child{{border:0}}
.it .k{{width:250px;flex:none;font-weight:700;font-size:52px;letter-spacing:.04em;line-height:1;color:{BL};text-shadow:4px 4px 0 {GR}}}
.it .v{{flex:1;font-family:Bitter,serif;font-weight:600;font-size:34px;line-height:1.4;color:{INK}}}""")
    return deco_page(inner, frame, q, i, n)

CHECK = """()=>{const f=document.querySelector('.ft').getBoundingClientRect().top;let m=0,w=[];
document.querySelectorAll('.line,.meta,.t,.fo,.lst,.unit,.today').forEach(e=>{const r=e.getBoundingClientRect();m=Math.max(m,r.bottom);if(r.right>1040)w.push('kenara taşan: '+e.className)});
if(f-m<60)w.push('sıkışık: alt boşluk '+Math.round(f-m)+' px');return w}"""

def main(spec_path, out):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    kose = spec["kose"]; out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        if True:
            pages = spec["pages"]
            for i, p in enumerate(pages):
                doc = (NEO[p["type"]](p, i, len(pages)) if kose == "bulten" else ekran(p, i, len(pages)) if kose == "ekran" else (perde_cover if p["type"] == "cover" else perde_facts)(p, i, len(pages)))
                pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(doc); pg.wait_for_timeout(250)
                for w in pg.evaluate(CHECK): print(f"UYARI {i+1}: {w}")
                f = out / f"{i+1:02d}-{kose}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
