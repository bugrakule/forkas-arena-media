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

# ---------------- ARENA BÜLTEN: Neoklasik ----------------
MR = "#F4EEE2"   # mermer krem
def roma(n):
    v = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    s = ""
    for a, r in v:
        while n >= a: s += r; n -= a
    return s

def meander(y, h=34, col=PA):
    # Yunan meander (Grek anahtarı) bordürü: SVG desen
    return (f'<defs><pattern id="mk{y}" x="0" y="{y}" width="{h*2}" height="{h}" patternUnits="userSpaceOnUse">'
            f'<path d="M2 {h-2} V2 H{h*1.5} V{h*0.75} H{h*0.5} V{h*0.4} H{h} " fill="none" stroke="{col}" stroke-width="4"/>'
            f'<path d="M{h*1.5} {h-2} H{h*2}" stroke="{col}" stroke-width="4"/></pattern></defs>'
            f'<rect x="60" y="{y}" width="960" height="{h}" fill="url(#mk{y})"/>'
            f'<line x1="60" y1="{y-6}" x2="1020" y2="{y-6}" stroke="{col}" stroke-width="3"/>'
            f'<line x1="60" y1="{y+h+6}" x2="1020" y2="{y+h+6}" stroke="{col}" stroke-width="3"/>')

def column(x, y, h, w=64, col=PA):
    flutes = "".join(f'<line x1="{x+10+k*(w-20)/4:.1f}" y1="{y+40}" x2="{x+10+k*(w-20)/4:.1f}" y2="{y+h-40}" stroke="{BL}" stroke-width="3" opacity=".45"/>' for k in range(5))
    return (f'<rect x="{x-12}" y="{y}" width="{w+24}" height="14" fill="{col}"/>'          # abaküs
            f'<path d="M{x-6} {y+14} Q{x+w/2} {y+38} {x+w+6} {y+14} Z" fill="{col}"/>'      # ekin
            f'<circle cx="{x-4}" cy="{y+24}" r="9" fill="none" stroke="{col}" stroke-width="4"/>'
            f'<circle cx="{x+w+4}" cy="{y+24}" r="9" fill="none" stroke="{col}" stroke-width="4"/>'   # volütler (İon)
            f'<rect x="{x}" y="{y+34}" width="{w}" height="{h-68}" fill="{col}"/>{flutes}'
            f'<rect x="{x-8}" y="{y+h-34}" width="{w+16}" height="14" fill="{col}"/>'
            f'<rect x="{x-16}" y="{y+h-20}" width="{w+32}" height="20" fill="{col}"/>')

def pediment(y=150, col=PA):
    return (f'<polygon points="90,{y+150} 540,{y} 990,{y+150}" fill="none" stroke="{col}" stroke-width="8"/>'
            f'<polygon points="140,{y+138} 540,{y+22} 940,{y+138}" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<rect x="70" y="{y+150}" width="940" height="16" fill="{col}"/>')

def laurel(cx, cy, r, col=GR):
    import math
    leaves = []
    for side in (-1, 1):
        for k in range(11):
            a = math.radians(110 + k * 14)          # alt yaydan yukarı
            x = cx + side * r * math.cos(a) * -1; yy = cy + r * math.sin(a) * -1 + 0
            ang = (math.degrees(a) - 90) * side
            leaves.append(f'<ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="11" ry="26" fill="{col}" transform="rotate({ang:.0f} {x:.1f} {yy:.1f})"/>')
    return "".join(leaves)

NEO_CSS = f"""*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{BL};color:{MR};font-family:'TeX Gyre Pagella',Cardo,serif;
 background-image:radial-gradient(ellipse at 50% 40%,rgba(255,255,255,.07),transparent 70%)}}
svg.bg{{position:absolute;inset:0}}
.C{{font-family:'TeX Gyre Pagella',serif;text-transform:uppercase}}
.brand{{position:absolute;top:66px;left:0;right:0;text-align:center;font-size:22px;letter-spacing:.42em}}
.brand img{{width:46px;height:46px;border-radius:50%;vertical-align:middle;margin-right:14px}}
.ped{{position:absolute;top:258px;left:0;right:0;text-align:center;font-size:26px;letter-spacing:.34em;color:{GR}}}
.ttl{{position:absolute;top:330px;left:0;right:0;text-align:center;font-weight:700;font-size:92px;letter-spacing:.07em;line-height:1}}
.sub{{position:absolute;top:452px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.34em;color:{GR}}}
.lg{{width:96px;height:96px;object-fit:contain;background:{MR};border-radius:50%;padding:10px;border:4px solid {GR}}}
.ft{{position:absolute;left:90px;right:90px;bottom:54px;display:flex;align-items:center;font-size:22px;letter-spacing:.06em}}
.ft .s{{font-style:italic;font-size:24px;opacity:.9}}.ft .n{{margin-left:auto;letter-spacing:.3em}}
"""

def neo_page(body, css, svg, p, i, n, sub):
    nav = f'{roma(i+1)} / {roma(n)}' + (' · KAYDIR →' if i < n - 1 else '') if n > 1 else ''
    return (f'<!doctype html><html lang=tr><head><meta charset=utf-8><style>{NEO_CSS}{css}</style></head><body>'
            f'<svg class=bg width=1080 height=1350>{pediment()}{column(100, 520, 640)}{column(916, 520, 640)}{meander(1216)}{svg}</svg>'
            f'<div class="brand C"><img src="{LOGO}">FORKAS ARENA</div>'
            f'<div class="ped C">{p.get("roma_tarih","")}</div>'
            f'<div class="ttl C">{p.get("title","ARENA BÜLTEN")}</div><div class="sub C">{sub}</div>{body}'
            f'<div class=ft><span class=s>{("Kaynak: " + p["source"]) if p.get("source") else ""}</span><span class="n C">{nav}</span></div></body></html>')

def logo_img(team):
    u = RN.logo_uri(team)
    return f'<img class=lg src="{u}">' if u else f'<span class="lg C" style="display:inline-flex;align-items:center;justify-content:center;color:{BL};font-size:24px">{team[:3]}</span>'

def neo_cover(p, i, n):
    hs, as_ = [x.strip() for x in p["score"].split("-")]
    g = lambda gl: f'<div class=gl>{", ".join(gl)}</div>' if gl else '<div class=gl>&nbsp;</div>'
    body = (f'<div class=sc><div class=tm>{logo_img(p["home"])}<div class="nm C">{p["home"]}</div>{g(p.get("home_goals"))}</div>'
            f'<div class="num C">{hs}<span>–</span>{as_}</div>'
            f'<div class=tm>{logo_img(p["away"])}<div class="nm C">{p["away"]}</div>{g(p.get("away_goals"))}</div></div>'
            f'<div class="cmp C">{p.get("comp","")}</div>'
            f'<div class=today><span class=C>BUGÜN</span>{p["today"]}</div>')
    css = f""".sc{{position:absolute;top:560px;left:200px;right:200px;display:flex;align-items:flex-start;justify-content:space-between}}
.tm{{width:220px;text-align:center}}.tm .lg{{width:124px;height:124px}}
.nm{{font-weight:700;font-size:30px;letter-spacing:.08em;margin-top:16px;line-height:1.15}}
.gl{{font-style:italic;font-size:22px;line-height:1.35;margin-top:8px;color:{GR}}}
.num{{font-weight:700;font-size:150px;line-height:1;margin-top:-6px;white-space:nowrap}}.num span{{color:{GR};margin:0 10px}}
.cmp{{position:absolute;top:900px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.34em;color:{GR}}}
.today{{position:absolute;top:990px;left:220px;right:220px;text-align:center;font-size:38px;font-style:italic;line-height:1.35;padding:22px 0;border-top:3px solid {MR};border-bottom:3px solid {MR}}}
.today span{{display:block;font-style:normal;font-size:22px;letter-spacing:.42em;color:{GR};margin-bottom:6px}}"""
    return neo_page(body, css, laurel(540, 640, 120, "rgba(46,204,113,.55)"), p, i, n, p.get("sub", "DÜNÜN SONUÇLARI · BUGÜNÜN MAÇLARI"))

def neo_results(p, i, n):
    rows = ""
    for gr in p["groups"]:
        rows += f'<div class="gh C">— {gr["comp"]} —</div>'
        for r in gr["rows"]:
            h, s, a = r[:3]
            rows += (f'<div class=r><span class="t C">{h}</span>{logo_img(h)}<span class="s C">{s.replace("-", "–")}</span>{logo_img(a)}<span class="t C ar">{a}</span></div>')
    css = f""".lst{{position:absolute;top:530px;left:210px;right:210px}}
.gh{{text-align:center;font-size:22px;letter-spacing:.36em;color:{GR};margin:6px 0 4px}}
.r{{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:2px solid rgba(244,238,226,.35)}}
.r .lg{{width:60px;height:60px;padding:6px;border-width:3px}}
.r .t{{flex:1;font-weight:700;font-size:24px;letter-spacing:.04em;line-height:1.15;text-align:right}}.r .ar{{text-align:left}}
.r .s{{width:120px;text-align:center;font-weight:700;font-size:46px}}"""
    return neo_page(f'<div class=lst>{rows}</div>', css, "", p, i, n, p.get("sub", "SONUÇLAR"))

def neo_program(p, i, n):
    rows = "".join(f'<div class=r><div class="h C">{t}</div><div class=m><div class=tm>{logo_img(h)}<span class=C>{h}</span><b>–</b><span class=C>{a}</span>{logo_img(a)}</div><div class=ch>{c}</div></div></div>'
                   for t, h, a, c in p["rows"])
    css = f""".lst{{position:absolute;top:540px;left:210px;right:210px}}
.r{{text-align:center;padding:24px 0;border-bottom:2px solid rgba(244,238,226,.35)}}
.h{{font-weight:700;font-size:72px;line-height:1;color:{MR}}}
.tm{{display:flex;align-items:center;justify-content:center;gap:12px;margin-top:12px;font-weight:700;font-size:24px;letter-spacing:.06em}}.tm b{{color:{GR}}}
.tm .lg{{width:58px;height:58px;padding:6px;border-width:3px}}
.ch{{font-style:italic;font-size:24px;color:{GR};margin-top:8px}}"""
    return neo_page(f'<div class=lst>{rows}</div>', css, "", p, i, n, p.get("sub", "PROGRAM"))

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
