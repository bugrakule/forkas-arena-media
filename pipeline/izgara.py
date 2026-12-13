"""Forkas Arena ızgara köşeleri — her köşe ayrı bir tasarım akımı.
  ARENA BÜLTEN (mavi)  : retro maç programı (render.py motoru) — mavi kâğıt paleti
  DEV EKRAN    (beyaz) : İsviçre / Uluslararası Tipografik Stil — ızgara, dev grotesk rakam, ince çizgiler
  PERDE ARKASI (yeşil) : Art Deco — güneş ışınları, basamaklı çerçeve, yelpaze köşeler, geometrik büyük harf
Kullanım: python3 pipeline/izgara.py <spec.json> <çıktı_klasörü>
spec: {"kose": "bulten", "slides": [render.py slaytları]}            (story slaytına "format":"post" verilir)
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
LOGO = "data:image/svg+xml;base64," + base64.b64encode((R / "brand/logo-yuvarlak.svg").read_bytes()).decode()

# ---------------- ARENA BÜLTEN: retro motor, mavi kâğıt ----------------
def mavi(doc):
    # Logo renkleri sabit: Forkas işareti palet değişiminden korunur (Buğra, 13 Ara)
    korunan = []
    def _sakla(m):
        korunan.append(m.group(0)); return f"@@LOGO{len(korunan)-1}@@"
    doc = re.sub(r'<svg viewBox="0 0 1080 1080".*?</svg>', _sakla, doc, flags=re.S)
    doc = _mavi(doc)
    for k, v in enumerate(korunan): doc = doc.replace(f"@@LOGO{k}@@", v)
    return doc

def _mavi(doc):
    doc = re.sub("#1E3A8A", "@@B", doc, flags=re.I)
    doc = re.sub("#EFE6D2", BL, doc, flags=re.I).replace("@@B", PA)
    doc = re.sub("#2B2B2B", PA, doc, flags=re.I)
    doc = doc.replace("rgba(30,58,138", "rgba(239,230,210")
    fix = f".kicker[style]:not(.kd){{color:{PA}!important}}.kicker:not([style]),.kicker.kd{{background:{GR}!important;color:{BL}!important}}.ft,.ft .src{{color:{PA}!important;opacity:.9}}.bgart{{opacity:.55}}"
    return doc.replace("</style>", fix + "</style>", 1)

# ---- Bülten kapak + bölüm ayıracı (Buğra, 13 Ara): kapak → 01 Dünün Özeti → … → 02 Günün Menüsü → …
BK_CSS = """<style>
.bk{flex:1;display:flex;flex-direction:column;min-height:0}
.bk-t{font-family:Anton,Impact,sans-serif;font-size:170px;line-height:1;white-space:nowrap;color:#1E3A8A;text-transform:uppercase;text-shadow:7px 7px 0 #2ECC71}
.bk-d{align-self:flex-start;font-family:'Archivo Black',Inter,sans-serif;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:#1E3A8A;margin-top:20px}
.bk-two{display:flex;gap:34px;margin-top:auto;padding:0 10px 12px 0}
.bk-c{flex:1;padding:0 28px 28px;display:flex;flex-direction:column;box-shadow:10px 10px 0 #2ECC71;border:4px solid #1E3A8A}
.bk-c.a{background:rgba(52,92,190,.88)}.bk-c.b{background:rgba(12,30,78,.92)}
.bk-h{align-self:flex-start;margin:-26px 0 18px -6px;font-family:'Archivo Black',Inter,sans-serif;font-size:32px;line-height:1;white-space:nowrap;text-transform:uppercase;padding:12px 18px;transform:rotate(-2deg);background:#2ECC71;color:#0B1D2A}
.bk-c.b .bk-h{background:#1E3A8A;color:#0B1D2A}
.bk-p{display:flex;align-items:center;gap:12px;font-family:Bitter,serif;font-weight:600;font-size:32px;line-height:1.25;color:#2B2B2B;padding:16px 0;border-bottom:2px dashed rgba(255,255,255,.25)}
.lg{display:flex;gap:4px;flex:none}.lg img{width:44px;height:44px;object-fit:contain}
.bk-s{margin-top:auto;padding-top:22px;font-family:'Archivo Black',Inter,sans-serif;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:#2ECC71}
.bl{flex:1;display:flex;flex-direction:column;justify-content:center}
.bl-h{align-self:flex-start;font-family:Anton,Impact,sans-serif;font-size:136px;line-height:1;white-space:nowrap;text-transform:uppercase;color:#1E3A8A;text-shadow:7px 7px 0 #2ECC71}
.bl-r{width:180px;height:10px;background:#2ECC71;margin:36px 0 30px}
.bl-i{display:flex;flex-direction:column;gap:16px}
.bl-i span{display:flex;align-items:center;gap:16px;font-family:'Archivo Black',Inter,sans-serif;font-size:28px;line-height:1.3;text-transform:uppercase;color:#1E3A8A;padding:16px 22px;border-left:10px solid #2ECC71}
.ton-a .bl-i span{background:rgba(52,92,190,.9)}.ton-b .bl-i span{background:rgba(12,30,78,.92)}
body .bk *,body .bl *{text-shadow:none}.bk-t,.bl-h{text-shadow:7px 7px 0 #2ECC71!important}
body.ton-a{background:#2A4CA6!important}body.ton-b{background:#142C66!important}
</style>"""

def _madde(x, cls):
    """x: "metin" ya da {"t": metin, "logo": [takım, …]} — logolar küçük, metnin solunda."""
    esc = RN.esc
    if isinstance(x, str): x = {"t": x}
    imgs = "".join(f'<img src="{u}">' for u in (RN.logo_uri(t) for t in x.get("logo", [])) if u)
    return f'<{cls[0]} class="{cls[1]}">' + (f'<span class="lg">{imgs}</span>' if imgs else "") + f'{esc(x["t"])}</{cls[0]}>'

def bulten_ozel(sl, i, n):
    """Kapak ve bölüm ayıracı: arka plan çizimi DURUR (taktik tahtası), yazılar dolu panellerde; başlıklar TEK SATIR;
    açık ton = Dünün Özeti, koyu ton = Günün Menüsü; takım logoları küçük."""
    base = {"type": "story", "format": "post", "title": ".", "tag": "Arena Bülten", "tag_sabit": True,
            "source": sl.get("source", ""), "name": sl.get("name", ""), "bg": sl.get("bg", "taktik")}
    W, H, doc = RN.slide_html(base, i, i, n)
    esc = RN.esc
    if sl["type"] == "bkapak":
        cols = ""
        for k, c in enumerate(sl["bolumler"]):
            oz = c["ozet"] if isinstance(c["ozet"], list) else [c["ozet"]]
            cols += (f'<div class="bk-c {"ab"[k]}"><div class="bk-h">{esc(c["baslik"])}</div>'
                     + "".join(_madde(x, ("div", "bk-p")) for x in oz) + f'<div class="bk-s">{esc(c["sayfa"])}</div></div>')
        main = (f'<div class="main"><div class="bk"><div class="bk-t">Arena Bülten</div><div class="bk-d">{esc(sl["tarih"])}</div>'
                f'<div class="bk-two">{cols}</div></div></div>')
    else:
        items = "".join(_madde(x, ("span", "")) for x in sl.get("icerik", []))
        main = f'<div class="main"><div class="bl"><div class="bl-h">{esc(sl["baslik"])}</div><div class="bl-r"></div><div class="bl-i">{items}</div></div></div>'
        doc = doc.replace("<body>", f'<body class="ton-{sl.get("ton", "a")}">', 1)
    doc = re.sub(r'<div class="main[^"]*">.*?(?=<div class="ft">)', lambda m: main, doc, count=1, flags=re.S)
    return W, H, doc.replace("</head>", BK_CSS + "</head>", 1)

ZAMAN = ("dün", "bugün", "yarın", "bu akşam", "bu gece", "gece", "dün gece", "dün akşam")

EK_LOGO = [("süper lig", "super-lig"), ("şampiyonlar ligi", "sampiyonlar-ligi"), ("avrupa ligi", "avrupa-ligi"),
           ("uluslar ligi", "uluslar-ligi"), ("formula 1", "formula-1"), ("nba", "nba")]

def zamansiz(t):
    return " · ".join(x for x in str(t).split(" · ") if x.strip().lower() not in ZAMAN)

def bulten_hazirla(sl):
    """Bülten sayfası: comp ve kicker'dan zaman öneki düşer; comp varsa sabit etikete (kicker) taşınır."""
    sl = dict(sl)
    if sl.get("type") in ("bkapak", "bolum"): return sl
    if sl.get("comp"):
        c = zamansiz(sl["comp"])
        if not sl.get("kicker"): sl["kicker"] = c
        sl.pop("comp")
    if sl.get("kicker"): sl["kicker"] = zamansiz(sl["kicker"])
    return sl

def _comp_svg(ad):
    t = ad.lower()
    for key, fn in EK_LOGO + RN.LEAGUE_LOGO:
        if key in t:
            fp = pathlib.Path(RN.LOGO_DIR) / "comp" / (fn + ".svg")
            if fp.exists(): return "data:image/svg+xml;base64," + base64.b64encode(fp.read_bytes()).decode()
    return None

def kicker_yana(doc):
    """Etiket SABİT yerde: sağ üstteki "ARENA BÜLTEN" yazısının hemen altında, sağa yaslı (Buğra, 13 Ara 10:59).
    Zaman önekleri ("Dün gece · ", "Bugün · ") silinir — yalnız organizasyon adı kalır; organizasyon logoları etiketin İÇİNDE.
    Başlık satırındaki organizasyon logosu kaldırılır: sağ üstte hep yalnız "Arena Bülten"."""
    doc = re.sub(r'<img class="cmpl"[^>]*>', '', doc)
    km0 = re.search(r'<div class="kicker"[^>]*>(.*?)</div>', doc)
    if km0:   # etiketle aynı bilgiyi tekrarlayan küçük lig yazısı (lbl) kalkar
        doc = re.sub(r'<div class="lbl"[^>]*>(.*?)</div>', lambda m: "" if m.group(1) and m.group(1).lower() in km0.group(1).lower() else m.group(0), doc)
    km = re.search(r'<div class="kicker"[^>]*>(.*?)</div>', doc)
    if not km: return doc
    parca = [x for x in km.group(1).split(" · ") if x.strip().lower() not in ZAMAN]
    if not parca: return doc.replace(km.group(0), "", 1)
    ic = ""
    for k, p in enumerate(parca):
        if k: ic += '<span class="kay">·</span>'
        for j, ad in enumerate(re.split(r"\s+ve\s+", p)):
            u = _comp_svg(RN.html.unescape(ad))
            if j: ic += '<span class="kay">ve</span>'
            ic += (f'<img class="klg" src="{u}">' if u else "") + f"<span>{ad}</span>"
    kd = "" if "style=" in km.group(0) else " kd"   # temasız (varsayılan) etiket: yeşil zemin, lacivert yazı
    kick = re.sub(r'(<div class="kicker)"([^>]*>).*?</div>', lambda m: f'{m.group(1)} ky{kd}"{m.group(2)}{ic}</div>', km.group(0), count=1)
    doc = doc.replace(km.group(0), "", 1)
    doc = re.sub(r'(<div class="hd">.*?)(</div>)', lambda m: m.group(1) + kick + m.group(2), doc, count=1, flags=re.S)
    css = (".kicker.ky{margin:0 0 0 auto!important;display:flex;align-items:center;gap:12px;text-shadow:none;white-space:nowrap;flex:none}"
           ".klg{height:40px;width:auto;max-width:90px;object-fit:contain;background:#fff;border-radius:6px;padding:4px 6px}"
           ".kay{opacity:.7}")
    return doc.replace("</style>", css + "</style>", 1)

def standart_hd(doc, kose="Arena Bülten"):
    """STANDART BAŞLIK (Buğra, 13 Ara 11:52): sol üstte logo + FORKAS ARENA, hemen altında köşe adı;
    sağ üstte yalnız etiket (lig vb.), aynı satırda. Sağdaki köşe adı yazısı kalkar."""
    doc = re.sub(r'<span class="tag">.*?</span>', '', doc, count=1)
    doc = doc.replace('<span class="brand">FORKAS ARENA</span>',
                      f'<span class="brand bb">FORKAS ARENA<small>{RN.esc(kose)}</small></span>', 1)
    css = (".hd{align-items:center!important;gap:18px}.hd svg{flex:none}.bb{display:flex;flex-direction:column;line-height:1.05;white-space:nowrap;flex:none}"
           ".bb small{font-size:22px;letter-spacing:.22em;color:#2ECC71;margin-top:6px;text-transform:uppercase}")
    return doc.replace("</style>", css + "</style>", 1)

SIGDIR_JS = """() => {   // marka bloğu ile etiket arasında EN AZ ~80 px (bir kelimelik) boşluk kalır; gerekirse etiket küçülür
  const pairs = [['.bb', '.kicker.ky'], ['.shd-b', '.shd-t']];
  for (const [bs, ks] of pairs) { const b = document.querySelector(bs), k = document.querySelector(ks); if (!b || !k) continue;
    let fs = parseFloat(getComputedStyle(k).fontSize);
    const gap = () => k.getBoundingClientRect().left - b.getBoundingClientRect().right;
    const hd = k.parentElement;
    while ((gap() < 80 || hd.scrollWidth > hd.clientWidth + 1) && fs > 14) { fs -= 1; k.style.fontSize = fs + 'px';
      k.querySelectorAll('.klg, .shd-l').forEach(i => i.style.setProperty('height', Math.round(fs * 1.45) + 'px', 'important')); } } }"""

def sayfa_no(doc, i, n):
    """Her bülten sayfasına: Kaydır → + 02 / 07 + noktalar (Buğra, 13 Ara)."""
    doc = re.sub(r'<span class="sw">.*?</span>|<span class="dots">.*?</span>', '', doc, flags=re.S)
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1))
    pg = ('<span class="sw">Kaydır →</span>' if i < n else '') + f'<span class="sw" style="margin-left:18px">{i:02d} / {n:02d}</span><span class="dots">{dots}</span>'
    return re.sub(r'(<div class="ft">.*?)(</div></div></body>)', lambda m: m.group(1) + pg + m.group(2), doc, count=1, flags=re.S)

def std_hd(kose, tag, renk, alt, etiket_zemin, etiket_yazi, font):
    """Standart başlık: sol üst logo + FORKAS ARENA, altında köşe adı; sağ üstte (varsa) etiket, aynı satırda."""
    u = _comp_svg(tag) if tag else None
    lg = f'<img class=shd-l src="{u}">' if u else ''
    et = (f'<span class=shd-t style="background:{etiket_zemin};color:{etiket_yazi}">{lg}{tag}</span>') if tag else ''
    return (f'<div class=shd style="color:{renk};font-family:{font}"><img src="{LOGO}">'
            f'<span class=shd-b>FORKAS ARENA<small style="color:{alt}">{kose}</small></span>{et}</div>')

SHD_CSS = (".shd{position:absolute;top:66px;left:80px;right:80px;display:flex;align-items:center;gap:18px;z-index:3}"
           ".shd img{width:58px;height:58px;border-radius:50%;flex:none}"
           ".shd-b{display:flex;flex-direction:column;font-weight:800;font-size:26px;letter-spacing:.14em;line-height:1.05;white-space:nowrap}"
           ".shd-b small{font-size:22px;letter-spacing:.22em;margin-top:6px}"
           ".shd-l{height:34px!important;width:auto!important;border-radius:5px!important;background:#fff;padding:3px 5px;margin-right:12px;vertical-align:middle}"
           ".shd-t{margin-left:auto;display:flex;align-items:center;white-space:nowrap;font-weight:800;font-size:24px;letter-spacing:.12em;text-transform:uppercase;padding:10px 20px}")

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
{SHD_CSS}
</style></head><body><div class=grid>{cols}</div>
{std_hd('DEV EKRAN', p.get('tag', ''), INK, BL, BL, '#fff', "'Inter Display',Inter,sans-serif")}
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
{SHD_CSS}
</style></head><body><svg class=bg width=1080 height=1350>{sunburst(540, 1350)}{svg_extra}
</svg>
{std_hd('PERDE ARKASI', p.get('tag', ''), BL, BL, BL, PA, "'TeX Gyre Adventor',sans-serif")}
{('<div class=ttl>' + p['_ttl'] + '</div>') if p.get('_ttl') else ''}<div class=sub style="top:{272 if p.get('_ttl') else 200}px">{p.get('_sub','BİLİYOR MUYDUN?')}</div>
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
document.querySelectorAll('.line,.meta,.t,.fo,.lst,.unit').forEach(e=>{const r=e.getBoundingClientRect();m=Math.max(m,r.bottom);if(r.right>1040)w.push('kenara taşan: '+e.className)});
if(f-m<60)w.push('sıkışık: alt boşluk '+Math.round(f-m)+' px');return w}"""

def main(spec_path, out):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    kose = spec["kose"]; out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        if kose == "bulten":
            sl_all = spec["slides"]
            for i, sl in enumerate(sl_all, 1):
                sl = bulten_hazirla(sl)
                W, H, doc = (bulten_ozel(sl, i, len(sl_all)) if sl.get('type') in ('bkapak', 'bolum') else RN.slide_html(sl, i, i, len(sl_all)))
                doc = sayfa_no(standart_hd(kicker_yana(doc) if sl.get('type') not in ('bkapak', 'bolum') else doc), i, len(sl_all))
                pg = b.new_page(viewport={"width": W, "height": H}); pg.set_content(mavi(doc)); pg.wait_for_timeout(200)
                pg.evaluate(RN.FIT_JS); pg.evaluate(SIGDIR_JS)
                for w in pg.evaluate(RN.CHECK_JS.replace("%(AIR)s", "90")): print(f"UYARI {i}: {w}")
                f = out / f"{i:02d}-bulten.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f)
        else:
            pages = spec["pages"]
            for i, p in enumerate(pages):
                doc = ekran(p, i, len(pages)) if kose == "ekran" else (perde_cover if p["type"] == "cover" else perde_facts)(p, i, len(pages))
                pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(doc); pg.wait_for_timeout(250); pg.evaluate(SIGDIR_JS)
                for w in pg.evaluate(CHECK): print(f"UYARI {i+1}: {w}")
                f = out / f"{i+1:02d}-{kose}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
