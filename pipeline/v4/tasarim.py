"""Forkas Arena v4 — ART DIRECTION RESET (Buğra, 13 Ara 16:45).
Altı sayfa, 1080×1350: Arena Bülten (kapak, dün gece, bugün) · Dev Ekran · Perde Arkası (kapak, iç).
Katmanlar: prosedürel fotoğrafik yüzeyler (brand/doku) + tipografi + bilgi grafiği. Gerçek kişi fotoğrafı yok.
Kullanım: python3 pipeline/v4/tasarim.py <çıktı klasörü>"""
import base64, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "pipeline"))
import render as RN
from playwright.sync_api import sync_playwright

D = R / "brand" / "doku"
NAVY, NAVY2, INK, GREEN, CREAM, WHITE = "#173B82", "#0B1F4D", "#0A1430", "#22C66B", "#F4EBD6", "#FFFFFF"


def uri(p, mime=None):
    p = pathlib.Path(p)
    mime = mime or {"jpg": "image/jpeg", "png": "image/png", "svg": "image/svg+xml"}[p.suffix[1:]]
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


T = {k: uri(D / f) for k, f in {"stad": "stadyum-gece.jpg", "stad2": "stadyum-gece-2.jpg", "yayin": "yayin-lacivert.jpg",
                                 "kagit": "kagit-beyaz.jpg", "arsiv": "arsiv-yesil.jpg", "kupur": "kupur.png",
                                 "file": "file-beyaz.png", "filek": "file-krem.png", "cim": "cim.jpg"}.items()}
LOGO = uri(R / "brand" / "logo-yuvarlak.svg")  # yeşil zemin yüzük gibi yuvarlak (Buğra, 13 Ara 16:57)
COMP = lambda n: uri(R / "brand" / "logos" / "comp" / f"{n}.svg")
CR = lambda t: RN.logo_uri(t)

GRAIN = ('<svg class=grain width=1080 height=1350><filter id=gr><feTurbulence type=fractalNoise baseFrequency=".85" '
         'numOctaves=3 seed=5 /><feColorMatrix values="0 0 0 0 {c} 0 0 0 0 {c} 0 0 0 0 {c} 0 0 0 {o} 0"/></filter>'
         '<rect width=1080 height=1350 filter="url(#gr)"/></svg>')

BASE_CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'Inter Display',Inter,sans-serif;-webkit-font-smoothing:antialiased}
.a{position:absolute}.grain{position:absolute;inset:0;pointer-events:none;z-index:50;mix-blend-mode:overlay}
.A{font-family:Anton,Impact,sans-serif}.B{font-family:'Bebas Neue',sans-serif}.O{font-family:Oswald,sans-serif}
.M{font-family:'IBM Plex Mono',monospace}.S{font-family:'TeX Gyre Bonum',Georgia,serif}.AB{font-family:'Archivo Black',sans-serif}
.nw{white-space:nowrap}
/* STANDART BAŞLIK: sol üst logo + FORKAS ARENA + köşe adı; sağ üst etiket, aynı satır, arada ≥80px */
.hd{position:absolute;left:64px;right:64px;top:56px;height:64px;display:flex;align-items:center;gap:16px;z-index:40}
.hd .lg{width:60px;height:60px;flex:none;border-radius:50%}
.hd .bb{display:flex;flex-direction:column;line-height:1.02;white-space:nowrap;flex:none;font-weight:800;font-size:25px;letter-spacing:.15em}
.hd .bb small{font-size:19px;letter-spacing:.26em;margin-top:6px;font-weight:700}
.hd .tg{margin-left:auto;display:flex;align-items:center;gap:12px;white-space:nowrap;font-weight:800;font-size:20px;letter-spacing:.14em;text-transform:uppercase;padding:9px 16px 9px 10px}
.hd .tg img{height:34px;width:auto;background:#fff;border-radius:5px;padding:3px 5px}
.ft{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:17px;font-weight:600;letter-spacing:.06em;z-index:40}
.dots{display:flex;gap:7px}.dots i{width:9px;height:9px;border-radius:50%;border:2px solid currentColor;opacity:.55}.dots i.on{background:currentColor;opacity:1}
"""

FIT_JS = """() => {const b=document.querySelector('.hd .bb'),k=document.querySelector('.hd .tg');if(!b||!k)return;
 let fs=parseFloat(getComputedStyle(k).fontSize);const g=()=>k.getBoundingClientRect().left-b.getBoundingClientRect().right;
 while(g()<80&&fs>13){fs-=1;k.style.fontSize=fs+'px';k.querySelectorAll('img').forEach(i=>i.style.height=Math.round(fs*1.6)+'px');}}"""

CHECK_JS = """() => {const out=[];document.querySelectorAll('.one').forEach(e=>{if(e.scrollWidth>e.clientWidth+2)out.push('taşıyor: '+e.textContent.slice(0,30));
 const lh=parseFloat(getComputedStyle(e).lineHeight)||parseFloat(getComputedStyle(e).fontSize)*1.2; if(e.getBoundingClientRect().height>lh*1.6)out.push('2 satır: '+e.textContent.slice(0,30));});return out;}"""


def hd(kose, kose_col, txt_col, tag="", tag_bg="", tag_col="", comps=()):
    imgs = "".join(f'<img src="{COMP(c)}">' for c in comps)
    t = f'<div class=tg style="background:{tag_bg};color:{tag_col}">{imgs}<span>{tag}</span></div>' if tag else ""
    return (f'<div class=hd style="color:{txt_col}"><img class=lg src="{LOGO}">'
            f'<div class=bb>FORKAS ARENA<small style="color:{kose_col}">{kose}</small></div>{t}</div>')


def ft(src, i, n, col):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) if n > 1 else ""
    sw = '<span style="margin-left:18px;font-weight:800;letter-spacing:.16em">KAYDIR →</span>' if n > 1 and i < n else ""
    return (f'<div class=ft style="color:{col}"><span style="opacity:.72">Kaynak: {src}</span>'
            f'<span style="display:flex;align-items:center;gap:14px"><span class=dots>{dots}</span>{sw}</span></div>')


def page(body, css="", bg="#000", grain=("1", ".05")):
    return (f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{BASE_CSS}{css}</style></head>"
            f"<body style=\"background:{bg}\">{body}{GRAIN.format(c=grain[0], o=grain[1])}</body></html>")


def crest(team, s, ring=None, extra=""):
    st = f"background:{ring};border-radius:50%;padding:{int(s * .13)}px;box-shadow:0 10px 30px rgba(0,0,0,.45);" if ring else ""
    return f'<img src="{CR(team)}" style="width:{s}px;height:{s}px;object-fit:contain;flex:none;{st}{extra}">'


# =====================================================================================
# 1 · ARENA BÜLTEN — KAPAK  "Gece manşeti": stadyum ışığı, dev metalik skor, yayın alt-bandı
# =====================================================================================
def bulten_kapak():
    css = f"""
.bg{{inset:0;background:url({T['stad']}) center/cover}}
.shade{{inset:0;background:linear-gradient(180deg,rgba(5,12,34,.35) 0%,rgba(5,12,34,0) 22%,rgba(5,12,34,.2) 50%,rgba(5,12,34,.95) 70%)}}
.kick{{left:64px;top:176px;display:flex;align-items:center;gap:14px;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.22em}}
.kick b{{width:44px;height:4px;background:{GREEN}}}
.ttl{{left:64px;top:212px;font-size:96px;line-height:1;color:#fff;letter-spacing:.005em;text-shadow:0 6px 30px rgba(0,0,0,.5)}}
.score{{left:0;right:0;top:350px;text-align:center;font-size:450px;line-height:.86;letter-spacing:-.02em;
  background:linear-gradient(176deg,#ffffff 0%,#e9eef8 38%,#9fb0cf 52%,#ffffff 64%,#c9d3e6 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 24px 40px rgba(0,0,0,.55))}}
.score em{{font-style:normal;background:linear-gradient(176deg,#7dffb4,{GREEN} 55%,#0f8a47);-webkit-background-clip:text;color:transparent;margin:0 .03em}}
.team{{top:762px;display:flex;align-items:center;gap:18px}}
.team span{{font-size:38px;letter-spacing:.06em;color:#fff}}
.bar{{left:0;right:0;top:902px;height:118px;background:linear-gradient(90deg,rgba(11,31,77,.96),rgba(23,59,130,.92));clip-path:polygon(0 0,100% 0,100% 100%,0 100%);
  border-top:5px solid {GREEN};display:flex;align-items:center;padding:0 64px;gap:26px}}
.bar .lbl{{font-size:19px;font-weight:800;letter-spacing:.2em;color:{GREEN};writing-mode:horizontal-tb}}
.chip{{display:flex;align-items:baseline;gap:10px;color:#fff;font-size:29px;font-weight:700}}
.chip b{{font-family:'IBM Plex Mono';font-size:24px;color:{INK};background:{GREEN};padding:3px 9px;border-radius:3px}}
.tick{{left:0;right:0;top:1060px;height:150px;background:{GREEN};color:{INK};display:flex;align-items:center;padding:0 64px;gap:28px;
  clip-path:polygon(0 18%,100% 0,100% 100%,0 100%)}}
.tick .t{{font-size:88px;line-height:1;padding-top:16px}}
.tick .m{{display:flex;flex-direction:column;gap:6px;padding-top:18px}}
.tick .m small{{font-size:19px;font-weight:800;letter-spacing:.22em}}
.tick .m span{{font-size:36px;font-weight:800;letter-spacing:.01em}}
.tick .cr{{margin-left:auto;display:flex;padding-top:16px;flex:none}}
.tick .m{{min-width:0}}
"""
    body = f"""<div class="a bg"></div><div class="a shade"></div>

{hd("ARENA BÜLTEN", GREEN, "#fff", "Süper Lig", "#fff", NAVY2, ["super-lig"])}
<div class="a kick nw"><b></b>13 ARALIK 2026 · PAZAR</div>
<div class="a ttl A nw one">DÜN GECE SÜPER LİG</div>
<div class="a score A nw">0<em>–</em>4</div>
<div class="a team" style="left:64px">{crest("Eyüpspor", 96, "#fff")}<span class="A nw">EYÜPSPOR</span></div>
<div class="a team" style="right:64px"><span class="A nw">GALATASARAY</span>{crest("Galatasaray", 96, "#fff")}</div>
<div class="a bar"><span class="lbl nw">GOLLER</span>
  <span class="chip nw">Batrakov <b>17'</b></span><span class="chip nw">Eren <b>32'</b></span><span class="chip nw">Sara <b>34'</b></span><span class="chip nw">Nhaga <b>83'</b></span></div>
<div class="a tick"><span class="t A nw">19.00</span>
  <div class=m><small class=nw>BU AKŞAM · KADIKÖY</small><span class="nw one" style="font-size:28px">Bu akşam 19.00'da Kadıköy'de derbi var.</span></div>
  <div class=cr>{crest("Fenerbahçe", 76, "#fff")}{crest("Trabzonspor", 76, "#fff", "margin-left:-14px")}</div></div>
{ft("Hürriyet, Fanatik, HT Spor", 1, 3, "#fff")}"""
    return page(body, css, "#050c22", ("1", ".06"))


# =====================================================================================
# 2 · ARENA BÜLTEN — DÜN GECE  "Yayın skor tabelası": eğik skor şeritleri, manşet maç büyük
# =====================================================================================
def bulten_dun():
    ms = [("Eyüpspor", "Galatasaray", "0", "4", [], ["Batrakov 17'", "Eren 32'", "Sara 34'", "Nhaga 83'"], "super-lig"),
          ("Alanyaspor", "Samsunspor", "1", "2", ["Makouta 59'"], ["Sekongo 31'", "Bayo 45'"], "super-lig"),
          ("Erzurumspor", "Kasımpaşa", "0", "1", [], ["Hajradinovic 8'"], "super-lig"),
          ("Liverpool", "Leeds United", "0", "0", [], [], "premier-league")]
    css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.big{{right:-60px;top:120px;font-size:430px;line-height:.8;color:rgba(255,255,255,.04);letter-spacing:-.02em}}
.ttl{{left:64px;top:170px;font-size:118px;line-height:1;color:#fff}}
.sub{{left:68px;top:300px;color:{GREEN};font-weight:800;font-size:21px;letter-spacing:.24em}}
.rows{{left:40px;right:40px;top:372px;display:flex;flex-direction:column;gap:30px}}
.row{{position:relative;display:grid;grid-template-columns:1fr 200px 1fr;align-items:center;min-height:150px;
  background:linear-gradient(90deg,rgba(6,16,44,.86),rgba(18,44,104,.78));border-left:8px solid {GREEN};
  clip-path:polygon(0 0,100% 0,98% 100%,0 100%);box-shadow:0 18px 40px rgba(0,0,0,.35)}}
.row.h{{min-height:250px;background:linear-gradient(90deg,rgba(255,255,255,.98),rgba(232,238,250,.96));border-left-color:{GREEN}}}
.side{{display:flex;align-items:center;gap:16px;padding:0 22px;color:#fff;min-width:0}}
.side.r{{justify-content:flex-end;text-align:right}}
.side .n{{font-size:34px;font-weight:800;letter-spacing:.02em;white-space:nowrap}}
.row.h .side{{color:{INK}}} .row.h .side .n{{font-size:36px}}
.sc{{height:100%;display:flex;align-items:center;justify-content:center;gap:10px;background:{NAVY2};color:#fff;font-size:64px;line-height:1}}
.row.h .sc{{background:{INK};font-size:96px}}
.sc em{{font-style:normal;color:{GREEN}}}
.gl{{grid-column:1/-1;display:flex;justify-content:space-between;padding:0 22px 16px;font-family:'IBM Plex Mono';font-size:21px;color:rgba(255,255,255,.75);gap:20px}}
.row.h .gl{{color:{NAVY}}}
.cl{{position:absolute;right:28px;top:-1px;height:30px}}
"""
    rows = ""
    for k, (h, a, hs, as_, hg, ag, comp) in enumerate(ms):
        cls = "row h" if k == 0 else "row"
        s = 100 if k == 0 else 80
        gl = f'<div class=gl><span>{" · ".join(hg)}</span><span>{" · ".join(ag)}</span></div>' if (hg or ag) else ""
        rows += (f'<div class="{cls}"><div class=side>{crest(h, s)}<span class=n>{h}</span></div>'
                 f'<div class="sc A">{hs}<em>–</em>{as_}</div>'
                 f'<div class="side r"><span class=n>{a}</span>{crest(a, s)}</div>{gl}</div>')
    body = f"""<div class="a bg"></div>
<div class="a big A nw">15</div>
{hd("ARENA BÜLTEN", GREEN, "#fff", "Süper Lig ve Premier Lig", "#fff", NAVY2, ["super-lig", "premier-league"])}
<div class="a ttl A nw one">DÜN GECE</div>
<div class="a sub nw">SONUÇLAR · GOLLER</div>
<div class="a rows">{rows}</div>
{ft("Hürriyet, Fanatik, NBC Sports", 2, 3, "#fff")}"""
    return page(body, css, "#081a44", ("1", ".05"))


# =====================================================================================
# 3 · ARENA BÜLTEN — BUGÜN  "Maç önü grafiği": taşan dev armalar, çapraz bölünme, bilgi paneli
# =====================================================================================
def bulten_bugun():
    css = f"""
.bg{{inset:0;background:url({T['stad2']}) center/cover}}
.l{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,rgba(14,28,80,.88) 0 49.8%,transparent 50%)}}
.r{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,transparent 50.2%,rgba(110,18,40,.55) 50.2%)}}
.cut{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,transparent 49.4%,{GREEN} 49.5% 50.5%,transparent 50.6%)}}
.ghost{{opacity:.20;filter:saturate(.8)}}
.kick{{left:64px;top:170px;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.22em}}
.ttl{{left:64px;top:206px;font-size:112px;line-height:1;color:#fff}}
.vs{{left:0;right:0;top:450px;display:flex;justify-content:space-between;align-items:center;padding:0 40px}}
.tm{{display:flex;flex-direction:column;align-items:center;gap:18px;width:300px}}
.tm span{{color:#fff;font-size:40px;letter-spacing:.06em}}
.mid{{display:flex;flex-direction:column;align-items:center;gap:4px;color:#fff}}
.mid .t{{font-size:150px;line-height:.9;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.mid small{{font-weight:800;font-size:20px;letter-spacing:.26em;color:{GREEN}}}
.info{{left:64px;right:64px;top:900px;display:grid;grid-template-columns:repeat(4,1fr);background:rgba(6,14,40,.82);
  border-top:5px solid {GREEN};backdrop-filter:blur(2px)}}
.info div{{padding:22px 20px;border-right:1px solid rgba(255,255,255,.12)}}.info div:last-child{{border-right:0}}
.info small{{display:block;font-weight:800;font-size:16px;letter-spacing:.22em;color:{GREEN};margin-bottom:10px}}
.info b{{display:block;color:#fff;font-size:25px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.more{{left:64px;right:64px;top:1096px;display:flex;align-items:center;gap:20px;background:#fff;color:{INK};padding:20px 24px;
  clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%)}}
.more .h{{font-size:46px;line-height:1;color:{NAVY}}}
.more span{{font-size:26px;font-weight:800}}
.more em{{font-style:normal;margin-left:auto;font-size:17px;font-weight:800;letter-spacing:.14em;color:{NAVY}}}
"""
    body = f"""<div class="a bg"></div><div class="a l"></div><div class="a r"></div><div class="a cut"></div>
<img class="a ghost" src="{CR('Fenerbahçe')}" style="left:-210px;top:360px;width:640px">
<img class="a ghost" src="{CR('Trabzonspor')}" style="right:-210px;top:330px;width:640px">
{hd("ARENA BÜLTEN", GREEN, "#fff", "Süper Lig 15. hafta", "#fff", NAVY2, ["super-lig"])}
<div class="a kick nw">BUGÜN · DERBİ</div>
<div class="a ttl A nw one">KADIKÖY'DE DERBİ</div>
<div class="a vs"><div class=tm>{crest("Fenerbahçe", 200, "#fff")}<span class="A nw">FENERBAHÇE</span></div>
  <div class=mid><small class=nw>BAŞLAMA</small><span class="t A nw">19.00</span></div>
  <div class=tm>{crest("Trabzonspor", 200, "#fff")}<span class="A nw">TRABZONSPOR</span></div></div>
<div class="a info"><div><small>SAAT</small><b>19.00</b></div><div><small>KANAL</small><b>beIN SPORTS 1</b></div>
  <div><small>STAT</small><b>Chobani Stadyumu</b></div><div><small>HAKEM</small><b>A. Buğra Taşkınsoy</b></div></div>
<div class="a more"><span class="h A nw">16.00</span>{crest("Göztepe", 54)}<span class=nw>Göztepe – Konyaspor</span>{crest("Konyaspor", 54)}<em class=nw>beIN SPORTS MAX 1</em></div>
{ft("TFF, beIN SPORTS", 3, 3, "#fff")}"""
    return page(body, css, "#081a44", ("1", ".05"))


# =====================================================================================
# 4 · DEV EKRAN  "Derginin özel istatistik dosyası": çim dokulu dev 17, dakika çizelgesi, baskı detayları
# =====================================================================================
def dev_ekran():
    goals = [(17, "Batrakov"), (32, "Eren"), (34, "Sara"), (83, "Nhaga")]
    x0, x1 = 64, 1016
    X = lambda m: x0 + (x1 - x0) * m / 90
    marks = "".join(
        f'<div class=a style="left:{X(m) - 2}px;top:0;width:4px;height:70px;background:{INK if m != 83 else "#9aa4b8"}"></div>'
        f'<div class="a M nw" style="left:{X(m) - 40}px;top:{78 if k % 2 == 0 else 104}px;width:80px;text-align:center;font-size:17px;font-weight:600;color:{INK}">{m}\' {n}</div>'
        for k, (m, n) in enumerate(goals))
    ticks = "".join(f'<div class=a style="left:{X(m)}px;top:{28 if m % 45 else 18}px;width:1px;height:{16 if m % 45 else 36}px;background:{INK};opacity:.5"></div>'
                    for m in range(0, 91, 5))
    css = f"""
.bg{{inset:0;background:url({T['kagit']}) center/cover}}
.blk{{left:0;top:0;width:1080px;height:640px;background:{NAVY};clip-path:polygon(0 0,100% 0,100% 82%,0 100%)}}
.blk2{{left:0;top:0;width:1080px;height:640px;background:url({T['yayin']}) center/cover;opacity:.55;mix-blend-mode:multiply;clip-path:polygon(0 0,100% 0,100% 82%,0 100%)}}
.halft{{right:0;top:0;width:520px;height:560px;opacity:.22;
  background-image:radial-gradient(circle,#fff 32%,transparent 34%);background-size:14px 14px;
  -webkit-mask-image:linear-gradient(225deg,#000 0,transparent 70%)}}
.dosya{{left:64px;top:172px;display:flex;align-items:center;gap:16px;color:#fff;font-weight:800;font-size:20px;letter-spacing:.24em}}
.dosya b{{background:{GREEN};color:{INK};padding:6px 12px}}
.num{{left:34px;top:208px;font-size:700px;line-height:.82;letter-spacing:-.045em;
  background:url({T['cim']}) center 30%/cover;-webkit-background-clip:text;color:transparent;
  -webkit-text-stroke:0;filter:drop-shadow(14px 22px 0 rgba(10,20,48,.92)) drop-shadow(0 30px 40px rgba(0,0,0,.35))}}
.unit{{left:640px;top:236px;color:#fff;font-size:92px;line-height:.92;text-align:left}}
.unit span{{display:block;white-space:nowrap}}
.unit .g{{color:{GREEN}}}
.mins{{left:640px;top:440px;color:rgba(255,255,255,.8);font-weight:700;font-size:21px;letter-spacing:.06em;line-height:1.5}}
.line{{left:64px;top:820px;width:620px;color:{INK};font-size:42px;line-height:1.18;font-weight:700;letter-spacing:-.01em}}
.meta{{left:730px;top:826px;width:290px;color:{NAVY};font-weight:800;font-size:19px;letter-spacing:.12em;line-height:1.6;border-left:4px solid {GREEN};padding-left:18px}}
.tl{{left:0;top:1090px;width:1080px;height:140px}}
.tlbar{{left:64px;right:64px;top:28px;height:16px;background:#e3e1d8}}
.tlhot{{top:20px;height:32px;background:{GREEN}}}
.tlcap{{left:64px;top:1036px;color:{INK};font-weight:800;font-size:18px;letter-spacing:.22em}}
.reg{{width:34px;height:34px;border:2px solid {INK};border-radius:50%;opacity:.35}}
.reg::before,.reg::after{{content:'';position:absolute;background:{INK}}}
.reg::before{{left:15px;top:-8px;width:2px;height:48px}}.reg::after{{top:15px;left:-8px;height:2px;width:48px}}
.folio{{right:64px;top:1036px;color:{INK};font-family:'IBM Plex Mono';font-size:17px;opacity:.7}}
"""
    hot = f'<div class="a tlhot" style="left:{X(17)}px;width:{X(34) - X(17)}px"></div>'
    body = f"""<div class="a bg"></div><div class="a blk"></div><div class="a blk2"></div><div class="a halft"></div>
{hd("DEV EKRAN", GREEN, "#fff", "Süper Lig", "#fff", NAVY2, ["super-lig"])}
<div class="a dosya nw"><b>ÖZEL DOSYA</b>GÜNÜN RAKAMI</div>
<div class="a num A nw">17</div>
<div class="a unit A"><span>DAKİKADA</span><span class=g>3 GOL</span></div>
<div class="a mins M nw">17' → 34'<br>EYÜPSPOR 0-4 GALATASARAY</div>
<div class="a line">Galatasaray'ın ilk üç golü 17. ile 34. dakika arasında geldi.</div>
<div class="a meta">SÜPER LİG · 15. HAFTA<br>EYÜPSPOR 0-4 GALATASARAY<div style="display:flex;gap:10px;margin-top:12px">{crest("Eyüpspor", 46)}{crest("Galatasaray", 46)}</div></div>
<div class="a tlcap nw">MAÇIN 90 DAKİKASI · GOLLER</div><div class="a folio nw">NO. 001 · 13.12.2026</div>
<div class="a tl"><div class="a tlbar"></div>{hot}{ticks}{marks}
  <div class="a M nw" style="left:{X(17)}px;width:{X(34) - X(17)}px;top:-26px;text-align:center;font-size:16px;font-weight:700;color:{GREEN}">17 DK</div></div>
<div class="a reg" style="left:20px;top:760px"></div><div class="a reg" style="right:20px;top:760px"></div>
{ft("Hürriyet, haber.com", 1, 1, INK)}"""
    return page(body, css, "#f3f1ea", ("0", ".07"))


# =====================================================================================
# 5 · PERDE ARKASI — KAPAK  "Arşivden çıkan hikâye": eski gazete kupürü, kâğıttan kesilmiş 2000, file, damga
# =====================================================================================
def perde_kapak():
    css = f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}
.net{{inset:0;background:url({T['filek']}) center/cover;opacity:.06;mix-blend-mode:screen}}
.clip{{left:560px;top:118px;width:440px;transform:rotate(5deg);filter:drop-shadow(0 26px 30px rgba(0,0,0,.55));opacity:.96}}
.clip2{{left:-150px;top:1000px;width:360px;transform:rotate(-8deg);filter:drop-shadow(0 20px 24px rgba(0,0,0,.5));opacity:.45}}
.tape{{width:150px;height:44px;background:rgba(240,228,190,.72);box-shadow:0 2px 6px rgba(0,0,0,.2)}}
.yr{{left:46px;top:300px;font-size:430px;line-height:.82;letter-spacing:-.03em;
  background:linear-gradient(180deg,rgba(244,235,214,.98),rgba(226,212,178,.98)),url({T['kupur']});-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(10px 14px 0 rgba(6,40,24,.85)) drop-shadow(0 30px 40px rgba(0,0,0,.5))}}
.kick{{left:64px;top:186px;display:flex;align-items:center;gap:16px;color:{CREAM};font-weight:800;font-size:21px;letter-spacing:.26em}}
.kick b{{border:2px solid {CREAM};padding:6px 12px}}
.line{{left:64px;top:730px;width:600px;color:{CREAM};font-size:48px;line-height:1.12;text-shadow:0 4px 20px rgba(0,0,0,.4)}}
.stamp{{left:712px;top:800px;width:280px;height:280px;border-radius:50%;border:5px solid rgba(244,235,214,.82);color:rgba(244,235,214,.86);
  display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);text-align:center;
  box-shadow:inset 0 0 0 12px transparent,inset 0 0 0 15px rgba(244,235,214,.55)}}
.stamp small{{font-weight:800;font-size:18px;letter-spacing:.3em}}
.stamp b{{font-size:66px;line-height:1;margin:6px 0}}
.date{{left:0;right:0;top:1150px;height:92px;background:{CREAM};color:#0d3a24;display:flex;align-items:center;justify-content:space-between;padding:0 64px}}
.date span{{font-size:52px;line-height:1;letter-spacing:.04em}}
.date em{{font-style:normal;font-weight:800;font-size:18px;letter-spacing:.24em}}
"""
    body = f"""<div class="a bg"></div>
<img class="a clip2" src="{T['kupur']}"><img class="a clip" src="{T['kupur']}">
<div class="a tape" style="left:720px;top:110px;transform:rotate(-6deg)"></div><div class="a tape" style="left:930px;top:770px;transform:rotate(14deg)"></div>
<div class="a net"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 30% 40%,transparent 30%,rgba(3,24,14,.55) 100%)"></div>
{hd("PERDE ARKASI", CREAM, CREAM, "UEFA Kupası", CREAM, "#0d3a24")}
<div class="a kick nw"><b>ARŞİV</b>BİLİYOR MUYDUN?</div>
<div class="a yr A nw">2000</div>
<div class="a line S">Galatasaray, UEFA Kupası'nı kazanan ilk Türk takımı oldu.</div>
<div class="a stamp"><small>FİNAL</small><b class=A>17.05</b><small>KOPENHAG</small></div>
<img class=a src="{CR('Galatasaray')}" style="left:64px;top:1010px;width:110px;height:110px;object-fit:contain;filter:drop-shadow(0 10px 20px rgba(0,0,0,.5))">
<div class="a date"><span class="A nw">17 MAYIS 2000 · KOPENHAG</span><em class=nw>UEFA KUPASI FİNALİ</em></div>
{ft("UEFA arşivi", 1, 2, CREAM)}"""
    return page(body, css, "#0a3a22", ("1", ".07"))


# =====================================================================================
# 6 · PERDE ARKASI — İÇ  "Maç dosyası": arşiv kartları asimetrik, maç künyesi şeridi
# =====================================================================================
def perde_ic():
    items = [("0-0", "Arsenal'le 120 dakikada gol çıkmadı."), ("4-1", "Galatasaray kupayı penaltılarla aldı."),
             ("UZATMA", "Hagi uzatmada kırmızı kart gördü."), ("POPESCU", "Son penaltıyı Popescu gole çevirdi.")]
    pos = [(64, 536, -2.2), (556, 572, 1.6), (64, 902, 1.2), (556, 938, -1.8)]
    cards = ""
    for k, ((big, txt), (x, y, r)) in enumerate(zip(items, pos)):
        fs = 120 if len(big) <= 3 else 86
        cards += (f'<div class="a card" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">'
                  f'<div class="no M">DOSYA 0{k + 1}</div><div class="big A nw one" style="font-size:{fs}px">{big}</div>'
                  f'<div class="tx S">{txt}</div></div>')
    css = f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover;filter:brightness(.9)}}
.net{{inset:0;background:url({T['filek']}) center/cover;opacity:.05;mix-blend-mode:screen}}
.kick{{left:64px;top:182px;color:{CREAM};font-weight:800;font-size:21px;letter-spacing:.26em}}
.ttl{{left:56px;top:214px;font-size:150px;line-height:1;color:{CREAM};text-shadow:8px 10px 0 rgba(4,30,18,.8)}}
.match{{left:64px;right:64px;top:400px;height:84px;display:flex;align-items:center;gap:18px;background:rgba(244,235,214,.94);color:#0d3a24;padding:0 22px;
  box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.match span{{font-size:30px;font-weight:800}}
.match em{{font-style:normal;margin-left:auto;font-family:'IBM Plex Mono';font-size:18px;font-weight:600}}
.card{{width:460px;height:320px;background:url({T['kagit']}) center/cover;background-blend-mode:multiply;background-color:#efe4c8;color:#0d3a24;padding:26px 30px;
  box-shadow:0 22px 34px rgba(0,0,0,.45);border-top:10px solid {GREEN}}}
.card .no{{font-size:15px;letter-spacing:.2em;opacity:.7}}
.card .big{{line-height:1;margin:10px 0 12px;color:{NAVY}}}
.card .tx{{font-size:30px;line-height:1.22}}
.pin{{width:26px;height:26px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a8a,#a5121b);box-shadow:0 4px 6px rgba(0,0,0,.5)}}
"""
    pins = "".join(f'<div class="a pin" style="left:{x + 216}px;top:{y - 12}px"></div>' for x, y, _ in pos)
    body = f"""<div class="a bg"></div><div class="a net"></div>
{hd("PERDE ARKASI", CREAM, CREAM, "UEFA Kupası", CREAM, "#0d3a24")}
<div class="a kick nw">UEFA KUPASI FİNALİ</div>
<div class="a ttl A nw one">KOPENHAG</div>
<div class="a match">{crest("Galatasaray", 58)}<span class=nw>Galatasaray</span><span class="A nw" style="font-size:40px">0-0</span><span class=nw>Arsenal</span>{crest("Arsenal", 58)}<em class=nw>17.05.2000 · PEN. 4-1</em></div>
{cards}{pins}
{ft("UEFA arşivi", 2, 2, CREAM)}"""
    return page(body, css, "#0a3a22", ("1", ".07"))


PAGES = [("01-bulten-kapak", bulten_kapak), ("02-bulten-dun-gece", bulten_dun), ("03-bulten-bugun", bulten_bugun),
         ("04-dev-ekran", dev_ekran), ("05-perde-kapak", perde_kapak), ("06-perde-ic", perde_ic)]

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / "posts" / "onizleme-v4"); out.mkdir(parents=True, exist_ok=True)
    only = sys.argv[2:] or None
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, fn in PAGES:
            if only and not any(o in name for o in only): continue
            pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(fn()); pg.wait_for_timeout(300)
            pg.evaluate(FIT_JS)
            for w in pg.evaluate(CHECK_JS): print(f"UYARI {name}: {w}")
            pg.screenshot(path=str(out / f"{name}.jpg"), type="jpeg", quality=92); pg.close(); print(out / f"{name}.jpg")
        b.close()
