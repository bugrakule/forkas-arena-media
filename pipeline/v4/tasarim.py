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
TR = lambda t: str(t).replace("i", "İ").replace("ı", "I").upper()   # Türkçe büyük harf: i→İ (Buğra, 15 Ara)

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
.hd .tgs{margin-left:auto;display:flex;align-items:center;gap:10px;flex:none}
.hd .tg.ch{padding:9px 14px}
.hd .tg{display:flex;align-items:center;gap:12px;white-space:nowrap;font-weight:800;font-size:20px;letter-spacing:.14em;text-transform:uppercase;padding:9px 16px 9px 10px}
.hd .tg img{height:38px;width:auto;background:transparent;padding:0}  /* Buğra 23 Ara: logo arkası beyaz kutu değil, transparan */
.ft{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:17px;font-weight:600;letter-spacing:.06em;z-index:40}
.dots{display:flex;gap:7px}.dots i{width:9px;height:9px;border-radius:50%;border:2px solid currentColor;opacity:.55}.dots i.on{background:currentColor;opacity:1}
"""

FIT_JS = """() => {
 /* tek satırlık başlıklar sığmazsa küçülür (kenara 64px) */
 document.querySelectorAll('.one').forEach(e=>{let fs=parseFloat(getComputedStyle(e).fontSize);const lim=window.innerWidth-60;
   while(e.getBoundingClientRect().right>lim&&fs>20){fs-=2;e.style.fontSize=fs+'px';}});
const b=document.querySelector('.hd .bb'),k=document.querySelector('.hd .tgs');if(!b||!k)return;
 const ts=[...k.querySelectorAll('.tg')];let fs=parseFloat(getComputedStyle(ts[0]).fontSize);const g=()=>k.getBoundingClientRect().left-b.getBoundingClientRect().right;
 while(g()<80&&fs>12){fs-=1;ts.forEach(t=>{t.style.fontSize=fs+'px';t.style.padding=Math.round(fs*.42)+'px '+Math.round(fs*.7)+'px'});k.querySelectorAll('img').forEach(i=>i.style.height=Math.round(fs*1.6)+'px');}}"""

CHECK_JS = """() => {const out=[];
 /* TEKRAR: manşet, etiket, kicker, künye aynı bilgiyi tekrarlamaz (Buğra, 13 Ara 19:55) */
 {const stop=new Set(['bugün','dün','gece','hafta','akşam','maçı','maçlar','sonuç','sonuçlar','günün','ilk','için','olan','olarak','ile','değil']);
  const tok=t=>(t.toLocaleLowerCase('tr').match(/[a-zçğıöşü]{4,}/g)||[]).filter(w=>!stop.has(w)).map(w=>w.slice(0,6));
  const seen={};document.querySelectorAll('.ttl,.kick,.hd .tg,.match,.ev,.hl,.dosya,.lbl,.date em').forEach(e=>{if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return;
   new Set(tok(e.textContent)).forEach(w=>{(seen[w]=seen[w]||new Set()).add(e)});});
  Object.entries(seen).forEach(([w,s])=>{if(s.size>1)out.push('tekrar: '+w);});}
 /* ÇAKIŞMA: okunabilirlik için metin blokları birbirine binmez (Buğra, 13 Ara 17:09) — alt alta/yan yana en az 18px boşluk */
 const sel='.ttl,.kick,.date,.hl,.hero,.score,.tm,.team,.band,.bar,.tick,.sub,.row,.info,.more,.vs,.mid,.line,.meta,.unit,.num,.rng,.mins,.yr,.ev,.stamp,.lbl,.dosya,.match,.card,.cap,.folio,.src,.sig,.its,.rows,.hd .bb,.hd .tg';
 const els=[...document.querySelectorAll(sel)].filter(e=>e.offsetParent!==null&&e.textContent.trim());
 const box=e=>{const r=e.getBoundingClientRect();let t=r.top,b=r.bottom;
   if(['hero','score','num','yr'].some(c=>e.classList.contains(c))){const fs=parseFloat(getComputedStyle(e).fontSize);t=r.top+(r.height-fs*.74)/2;b=t+fs*.74;}
   return {l:r.left,r:r.right,t,b};};
 for(let i=0;i<els.length;i++)for(let j=i+1;j<els.length;j++){const A=els[i],B=els[j];if(A.contains(B)||B.contains(A))continue;
   if(['num','yr','hero'].some(c=>A.classList.contains(c)||B.classList.contains(c))&&!['unit','ttl','hl','tm','team','line','ev','kick','dosya','lbl','date'].some(c=>A.classList.contains(c)||B.classList.contains(c)))continue;
   if((A.classList.contains('num')&&B.classList.contains('unit'))||(B.classList.contains('num')&&A.classList.contains('unit')))continue;
   const a=box(A),b=box(B),g=18;
   if(a.l<b.r&&b.l<a.r&&a.t<b.b+g&&b.t<a.b+g)out.push('çakışma: '+(A.className.split(' ').pop())+' × '+(B.className.split(' ').pop()));}
document.querySelectorAll('.one').forEach(e=>{if(e.scrollWidth>e.clientWidth+2)out.push('taşıyor: '+e.textContent.slice(0,30));
 const lh=parseFloat(getComputedStyle(e).lineHeight)||parseFloat(getComputedStyle(e).fontSize)*1.2; if(e.getBoundingClientRect().height>lh*1.6)out.push('2 satır: '+e.textContent.slice(0,30));});return out;}"""


COMP_AUTO = [("süper lig", "super-lig"), ("premier", "premier-league"), ("şampiyonlar ligi", "sampiyonlar-ligi"), ("avrupa ligi", "avrupa-ligi"),
             ("uefa kupası", "uefa-kupasi"), ("süper kupa", "uefa-super-kupa"), ("uluslar ligi", "uluslar-ligi"), ("la liga", "la-liga"), ("serie a", "serie-a"),
             ("bundesliga", "bundesliga"), ("ligue 1", "ligue-1"), ("ufc", "ufc"), ("olimpiyat", "olimpiyat"), ("dünya kupası", "fifa"), ("fifa", "fifa"),
             ("euroleague", "euroleague"), ("nba", "nba"), ("formula 1", "formula-1"), ("f1", "formula-1"), ("wimbledon", "wimbledon"), ("roland garros", "roland-garros")]


def comps_for(tag):
    """Etiketten organizasyon logosu (yoksa boş). Logo bulunan her yerde kullanılır (Buğra, 13 Ara 17:10)."""
    t = str(tag).lower(); out = []
    if any(k in t for k in ("cev", "voleybol", "fivb")): return out  # CEV Şampiyonlar Ligi ≠ UEFA logosu
    for k, f in COMP_AUTO:
        if k in t and f not in out and (R / "brand" / "logos" / "comp" / f"{f}.svg").exists(): out.append(f)
    return out[:2]


def hd(kose, kose_col, txt_col, tag="", tag_bg="", tag_col="", comps=(), chips=()):
    """chips: [(metin, zemin, yazı)] — ikincil etiketler (ARŞİV, tarih, ÖZEL DOSYA…) sağ üstte etiketin YANINDA (Buğra, 13 Ara 19:55)."""
    comps = list(comps) or comps_for(tag)
    imgs = "".join(f'<img src="{COMP(c)}">' for c in comps)
    t = f'<div class=tg style="background:{tag_bg};color:{tag_col}">{imgs}<span>{tag}</span></div>' if tag else ""
    ch = "".join(f'<div class="tg ch" style="background:{b};color:{c}"><span>{x}</span></div>' for x, b, c in chips)
    t = f'<div class=tgs>{ch}{t}</div>' if (t or ch) else ""
    return (f'<div class=hd style="color:{txt_col}"><img class=lg src="{LOGO}">'
            f'<div class=bb>FORKAS ARENA<small style="color:{kose_col}">{kose}</small></div>{t}</div>')


def ft(src, i, n, col):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) if n > 1 else ""
    sw = '<span style="margin-left:18px;font-weight:800;letter-spacing:.16em">KAYDIR →</span>' if n > 1 and i < n else ""
    return (f'<div class=ft style="color:{col}"><span style="opacity:.72">Kaynak: {src}</span>'
            f'<span style="display:flex;align-items:center;gap:14px"><span class=dots>{dots}</span>{sw}</span></div>')



def foto_kat(p, ton="lacivert"):
    """Her sayfa türünde isteğe bağlı telifsiz fotoğraf katmanı (spec "foto", "foto_kaynak"; Buğra, 15 Ara).
    Köşenin diline göre tonlanır ve yazının okunurluğunu bozmayacak kadar geride kalır."""
    if not p or not p.get("foto"): return ""
    u = uri(R / "brand" / "foto" / p["foto"])
    bs = f'{p.get("foto_konum", "center")}/{p.get("foto_olcek", "cover")}'   # isteğe bağlı kırpma (ör. "center 0%" / "auto 190%")
    if ton == "beyaz":    # Dev Ekran: açık zeminde soluk gri baskı
        return (f'<div class=a style="inset:0;background:url({u}) {bs} no-repeat;filter:grayscale(1) contrast(1.1);opacity:.16;mix-blend-mode:multiply"></div>')
    if ton == "yesil":    # Perde Arkası: sepya, yeşil zemine gömülü
        return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) sepia(.55) contrast(1.1) brightness(.7);opacity:.38;mix-blend-mode:luminosity"></div>'
                f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(10,58,34,.55) 0,transparent 35%,transparent 60%,rgba(10,58,34,.8) 100%)"></div>')
    return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) contrast(1.15) brightness(.75);opacity:.45;mix-blend-mode:luminosity"></div>'
            f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(6,14,40,.6) 0,rgba(6,14,40,.15) 30%,rgba(6,14,40,.25) 60%,rgba(6,14,40,.85) 100%)"></div>')


def foto_src(p):
    src = (p or {}).get("source", "")
    return src + (f' · Foto: {p["foto_kaynak"]}' if p and p.get("foto_kaynak") else "")

def page(body, css="", bg="#000", grain=("1", ".05")):
    return (f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{BASE_CSS}{css}</style></head>"
            f"<body style=\"background:{bg}\">{body}{GRAIN.format(c=grain[0], o=grain[1])}</body></html>")


def crest(team, s, ring=None, extra=""):
    if not team or not CR(team): return ""   # logo yoksa boş daire çizme (PRENSİPLER: bulunamazsa koyma)
    st = f"background:{ring};border-radius:50%;padding:{int(s * .13)}px;box-shadow:0 10px 30px rgba(0,0,0,.45);" if ring else ""
    return f'<img src="{CR(team)}" style="width:{s}px;height:{s}px;object-fit:contain;flex:none;{st}{extra}">'


# =====================================================================================
# 1 · ARENA BÜLTEN — KAPAK  "Gece manşeti": stadyum ışığı, dev metalik skor, yayın alt-bandı
# =====================================================================================
def bulten_kapak(p, i=1, n=3):
    h, a = p['home'], p['away']; hs, as_ = p['score'].split('-'); tk = p.get('ticker', {})
    css = f"""
.bg{{inset:0;background:url({T['stad']}) center/cover}}
.shade{{inset:0;background:linear-gradient(180deg,rgba(5,12,34,.35) 0%,rgba(5,12,34,0) 22%,rgba(5,12,34,.2) 50%,rgba(5,12,34,.95) 70%)}}
.kick{{left:64px;top:160px;display:flex;align-items:center;gap:14px;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.22em}}
.kick b{{width:44px;height:4px;background:{GREEN}}}
.ttl{{left:64px;top:214px;font-size:92px;line-height:1;color:#fff;letter-spacing:.005em;text-shadow:0 6px 30px rgba(0,0,0,.5)}}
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
    chips = "".join(f'<span class="chip nw">{g.rsplit(" ",1)[0]} <b>{g.rsplit(" ",1)[1]}</b></span>' for g in p.get("goals", []))
    crs = "".join(crest(t, 76, "#fff", "" if k == 0 else "margin-left:-14px") for k, t in enumerate(tk.get("crests", [])))
    body = f"""<div class="a bg"></div>{foto_kat(p, "lacivert")}<div class="a shade"></div>

{hd("BÜLTEN", GREEN, "#fff", p.get("tag",""), "#fff", NAVY2, p.get("comps",[]))}
<div class="a kick nw"><b></b>{p["kicker"]}</div>
<div class="a ttl A nw one">{p["title"]}</div>
<div class="a score A nw">{hs}<em>–</em>{as_}</div>
<div class="a team" style="left:64px">{crest(h, 96, "#fff")}<span class="A nw">{TR(h)}</span></div>
<div class="a team" style="right:64px"><span class="A nw">{TR(a)}</span>{crest(a, 96, "#fff")}</div>
<div class="a bar"><span class="lbl nw">{p.get("bar_label","GOLLER")}</span>{"".join(f'<span class="chip nw">{c}</span>' for c in p["bar"]) if p.get("bar") else chips}</div>
<div class="a tick"><span class="t A nw">{tk.get("time","")}</span>
  <div class=m><small class=nw>{tk.get("label","")}</small><span class="nw one" style="font-size:28px">{tk.get("text","")}</span></div>
  <div class=cr>{crs}</div></div>
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, "#050c22", ("1", ".06"))


# =====================================================================================
# 2 · ARENA BÜLTEN — DÜN GECE  "Yayın skor tabelası": eğik skor şeritleri, manşet maç büyük
# =====================================================================================
def bulten_dun(p=None, i=2, n=3):
    ms0 = [("Eyüpspor", "Galatasaray", "0", "4", [], ["Batrakov 17'", "Eren 32'", "Sara 34'", "Nhaga 83'"], "super-lig"),
          ("Alanyaspor", "Samsunspor", "1", "2", ["Makouta 59'"], ["Sekongo 31'", "Bayo 45'"], "super-lig"),
          ("Erzurumspor", "Kasımpaşa", "0", "1", [], ["Hajradinovic 8'"], "super-lig"),
          ("Liverpool", "Leeds United", "0", "0", [], [], "premier-league")]
    ms = [(m["h"], m["a"], m["s"].split("-")[0], m["s"].split("-")[1], m.get("hg", []), m.get("ag", []), "") for m in p["matches"]] if p else ms0
    p = p or {"tag": "Süper Lig ve Premier Lig", "comps": ["super-lig", "premier-league"], "title": "DÜN GECE", "sub": "SONUÇLAR · GOLLER", "source": "Hürriyet, Fanatik, NBC Sports", "week": "15"}
    css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.big{{right:-60px;top:120px;font-size:430px;line-height:.8;color:rgba(255,255,255,.04);letter-spacing:-.02em}}
.ttl{{left:64px;top:164px;font-size:118px;line-height:1;color:#fff}}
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
.gl{{grid-column:1/-1;display:flex;justify-content:space-between;padding:0 22px 16px;font-family:'IBM Plex Mono';font-size:23px;font-weight:600;color:rgba(255,255,255,.9);gap:20px}}
.row.h .gl{{color:{NAVY}}}
.cl{{position:absolute;right:28px;top:-1px;height:30px}}
"""
    rows = ""
    for k, (h, a, hs, as_, hg, ag, comp) in enumerate(ms):
        cls = "row h" if (k == 0 and p.get("manset", True)) else "row"
        s = 100 if cls == "row h" else 80
        gl = f'<div class=gl><span>{" · ".join(hg)}</span><span>{" · ".join(ag)}</span></div>' if (hg or ag) else ""
        rows += (f'<div class="{cls}"><div class=side>{crest(h, s)}<span class=n>{h}</span></div>'
                 f'<div class="sc A">{hs}<em>–</em>{as_}</div>'
                 f'<div class="side r"><span class=n>{a}</span>{crest(a, s)}</div>{gl}</div>')
    body = f"""<div class="a bg"></div>{foto_kat(p, "lacivert")}
<div class="a big A nw">{p.get("week","")}</div>
{hd("BÜLTEN", GREEN, "#fff", p.get("tag",""), "#fff", NAVY2, p.get("comps",[]))}
<div class="a ttl A nw one">{p.get("title","DÜN GECE")}</div>
<div class="a sub nw">{p.get("sub","SONUÇLAR · GOLLER")}</div>
<div class="a rows">{rows}</div>
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, "#081a44", ("1", ".05"))


# =====================================================================================
# 3 · ARENA BÜLTEN — BUGÜN  "Maç önü grafiği": taşan dev armalar, çapraz bölünme, bilgi paneli
# =====================================================================================
def bulten_bugun(p=None, i=3, n=3):
    p = p or {"tag": "Süper Lig 15. hafta", "comps": ["super-lig"], "kicker": "BUGÜN · DERBİ", "title": "KADIKÖY'DE DERBİ", "home": "Fenerbahçe", "away": "Trabzonspor", "time": "19.00",
              "info": [["SAAT", "19.00"], ["KANAL", "beIN SPORTS 1"], ["STAT", "Chobani Stadyumu"], ["HAKEM", "A. Buğra Taşkınsoy"]],
              "more": [{"t": "16.00", "h": "Göztepe", "a": "Konyaspor", "k": "beIN SPORTS MAX 1"}], "source": "TFF, beIN SPORTS"}
    h, a = p["home"], p["away"]
    css = f"""
.bg{{inset:0;background:url({T['stad2']}) center/cover}}
.l{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,rgba(14,28,80,.88) 0 49.8%,transparent 50%)}}
.r{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,transparent 50.2%,rgba(110,18,40,.55) 50.2%)}}
.cut{{left:0;top:0;width:1080px;height:1350px;background:linear-gradient(115deg,transparent 49.4%,{GREEN} 49.5% 50.5%,transparent 50.6%)}}
.ghost{{opacity:.20;filter:saturate(.8)}}
.kick{{left:64px;top:150px;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.22em}}
.ttl{{left:64px;top:200px;font-size:104px;line-height:1;color:#fff}}
.vs{{left:0;right:0;top:450px;display:flex;justify-content:space-between;align-items:center;padding:0 40px}}
.tm{{display:flex;flex-direction:column;align-items:center;gap:18px;width:300px}}
.tm span{{color:#fff;font-size:40px;letter-spacing:.06em}}
.mid{{display:flex;flex-direction:column;align-items:center;gap:4px;color:#fff}}
.mid .t{{font-size:124px;line-height:.9;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.mid small{{font-weight:800;font-size:20px;letter-spacing:.26em;color:{GREEN};margin-bottom:14px}}
.info{{left:64px;right:64px;top:880px;display:grid;grid-template-columns:repeat(4,1fr);background:rgba(6,14,40,.82);
  border-top:5px solid {GREEN};backdrop-filter:blur(2px)}}
.info div{{padding:22px 20px;border-right:1px solid rgba(255,255,255,.12)}}.info div:last-child{{border-right:0}}
.info small{{display:block;font-weight:800;font-size:16px;letter-spacing:.22em;color:{GREEN};margin-bottom:10px}}
.info b{{display:block;color:#fff;font-size:25px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.more{{left:64px;right:64px;display:flex;align-items:center;gap:20px;background:#fff;color:{INK};padding:20px 24px;
  clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%)}}
.more .h{{font-size:46px;line-height:1;color:{NAVY}}}
.more span{{font-size:26px;font-weight:800}}
.more em{{font-style:normal;margin-left:auto;font-size:17px;font-weight:800;letter-spacing:.14em;color:{NAVY}}}
"""
    info = "".join(f'<div><small>{TR(k)}</small><b>{v}</b></div>' for k, v in p.get("info", []))
    more = "".join(f'<div class="a more" style="top:{1096 + j * 96}px"><span class="h A nw">{m["t"]}</span>{crest(m["h"], 54)}<span class=nw>{m["h"]} – {m["a"]}</span>{crest(m["a"], 54)}<em class=nw>{m.get("k","")}</em></div>' for j, m in enumerate(p.get("more", [])[:2]))
    body = f"""<div class="a bg"></div>{foto_kat(p, "lacivert")}<div class="a l"></div><div class="a r"></div><div class="a cut"></div>
<img class="a ghost" src="{CR(h)}" style="left:-210px;top:360px;width:640px">
<img class="a ghost" src="{CR(a)}" style="right:-210px;top:330px;width:640px">
{hd("BÜLTEN", GREEN, "#fff", p.get("tag",""), "#fff", NAVY2, p.get("comps",[]))}
<div class="a kick nw">{p.get("kicker","")}</div>
<div class="a ttl A nw one">{p["title"]}</div>
<div class="a vs"><div class=tm>{crest(h, 200, "#fff")}<span class="A nw">{TR(h)}</span></div>
  <div class=mid><small class=nw>BAŞLAMA</small><span class="t A nw">{p.get("time","")}</span></div>
  <div class=tm>{crest(a, 200, "#fff")}<span class="A nw">{TR(a)}</span></div></div>
<div class="a info">{info}</div>
{more}
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, "#081a44", ("1", ".05"))


# =====================================================================================
# 4 · DEV EKRAN  "Derginin özel istatistik dosyası": çim dokulu dev 17, dakika çizelgesi, baskı detayları
# =====================================================================================

def ekran_foto_blok(p):
    """Dev Ekran: konunun kahraman fotoğrafı lacivert bloğun sağında, ikili tonla (spec "foto_blok": true).
    Rakam ve birim okunsun diye soldan lacivert degrade; bloğun eğik kesimine kırpılır."""
    if not p or not p.get("foto") or not p.get("foto_blok"): return ""
    u = uri(R / "brand" / "foto" / p["foto"])
    kp = "clip-path:polygon(0 0,100% 0,100% 82%,0 100%)"
    # 20 Ara: foto katmanı 380px'ten başladığı için alt eğimi lacivert blokla aynı çizgide olmalı (x=380'de y≈600 → %93.7); yoksa altta gri kama kalır
    kpf = "clip-path:polygon(0 0,100% 0,100% 82%,0 93.7%)"
    ys = p.get("foto_sol_yumusak")   # [a, b]: fotoğraf bloğun solundan içeride başlıyorsa sert kenar yerine a→b px arası yumuşak geçiş
    mk = f"-webkit-mask-image:linear-gradient(90deg,transparent {ys[0]}px,#000 {ys[1]}px);" if ys else ""
    return (f'<div class=a style="left:380px;top:0;width:700px;height:640px;background:url({u}) {p.get("foto_konum", "center 15%")}/{p.get("foto_olcek", "cover")} no-repeat;'
            f'filter:grayscale(1) contrast(1.2) brightness(.95);mix-blend-mode:luminosity;opacity:.85;{mk}{kpf}"></div>'
            f'<div class=a style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(90deg,{NAVY} 0,{NAVY} 38%,rgba(23,59,130,.55) 62%,rgba(23,59,130,.25) 100%);mix-blend-mode:multiply;{kp}"></div>'
            f'<div class=a style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(90deg,rgba(11,31,77,.9) 0,rgba(11,31,77,.55) 45%,transparent 75%);{kp}"></div>')


def kunye(k):
    """Dev Ekran künyesi (Buğra, 15 Ara): olayın ne/nerede/ne zaman bilgisi etiketli sütunlarla. k: [[etiket, değer], …] (2–4)."""
    if not k: return ""
    hs = "".join(f'<div style="padding:14px 20px;border-left:4px solid {GREEN};background:rgba(23,59,130,.06)">'
                 f'<small style="display:block;font-weight:800;font-size:17px;letter-spacing:.22em;color:{GREEN}">{TR(a)}</small>'
                 f'<b style="display:block;margin-top:8px;font-weight:800;font-size:25px;line-height:1.2;color:{INK};white-space:nowrap">{b}</b></div>' for a, b in k)
    c = min(len(k), 3)
    return (f'<div class=a style="left:64px;right:64px;top:1004px;display:grid;grid-template-columns:repeat({c},1fr);gap:12px">{hs}</div>'
            '<style>.folio{top:186px!important;color:#fff!important;opacity:.85}</style>')

def dev_ekran(p=None, i=1, n=1):
    p = p or {"no": "001", "date": "13.12.2026", "tag": "Süper Lig", "comps": ["super-lig"], "number": "17", "unit": ["DAKİKADA", "3 GOL"],
              "range": "17' → 34'<br>EYÜPSPOR 0-4 GALATASARAY", "line": "Galatasaray'ın ilk üç golü 17. ile 34. dakika arasında geldi.",
              "meta": "SÜPER LİG · 15. HAFTA<br>EYÜPSPOR 0-4 GALATASARAY", "crests": ["Eyüpspor", "Galatasaray"],
              "timeline": {"label": "MAÇIN 90 DAKİKASI · GOLLER", "goals": [[17, "Batrakov"], [32, "Eren"], [34, "Sara"], [83, "Nhaga"]], "hot": [17, 34], "hot_label": "17 DK"},
              "source": "Hürriyet, haber.com"}
    tl = p.get("timeline") or {}
    goals = [tuple(g) for g in tl.get("goals", [])]
    hot_a, hot_b = (tl.get("hot") or [0, 0])
    x0, x1 = 64, 1016
    X = lambda m: x0 + (x1 - x0) * m / 90
    marks = "".join(
        f'<div class=a style="left:{X(m) - 2}px;top:0;width:4px;height:70px;background:{INK if hot_a <= m <= hot_b else "#9aa4b8"}"></div>'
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
  background:linear-gradient(174deg,transparent 0,transparent {p.get('num_bolum', 80)}%,{NAVY} {p.get('num_bolum', 80)}%,{NAVY2} 100%),url({uri(D / p['doku']) if p.get('doku') else T['cim']}) {p.get('doku_konum', 'center 100%/auto 320%')};-webkit-background-clip:text;color:transparent;
  -webkit-text-stroke:0;filter:drop-shadow(14px 22px 0 rgba(10,20,48,.92)) drop-shadow(0 30px 40px rgba(0,0,0,.35))}}
.unit{{left:640px;top:236px;color:#fff;font-size:92px;line-height:.92;text-align:left}}
.unit span{{display:block;white-space:nowrap;width:max-content}}  /* 24 Ara: satır kendi genişliğiyle ölçülür (uzun 2. satır 1. satırı küçültmesin) */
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
    hot = f'<div class="a tlhot" style="left:{X(hot_a)}px;width:{X(hot_b) - X(hot_a)}px"></div>' if hot_b > hot_a else ""
    u = p["unit"] if isinstance(p["unit"], list) else [p["unit"], ""]
    body = f"""<div class="a bg"></div>{"" if p.get("foto_blok") else foto_kat(p, "beyaz")}<div class="a blk"></div><div class="a blk2"></div>{ekran_foto_blok(p)}<div class="a halft"></div>
{hd("DEV EKRAN", GREEN, "#fff", p.get("tag",""), "#fff", NAVY2, p.get("comps",[]))}
<div class="a dosya nw"><b>ÖZEL DOSYA</b>GÜNÜN RAKAMI</div>
<div class="a num A nw" style="font-size:{640 if len(p['number']) <= 2 else (520 if len(p['number']) == 3 else 400)}px">{p['number']}</div>
<div class="a unit A" style="{f'left:{700 if len(p["number"]) <= 2 else 64}px;top:{236 if len(p["number"]) <= 2 else 600}px' if len(p['number']) <= 3 else f'left:64px;top:652px;font-size:76px;color:{INK}'}"><span class=one>{u[0]}</span><span class="g one">{u[1]}</span></div>
<div class="a mins M nw" style="{'left:700px' if len(p['number']) <= 2 else ('left:640px;top:612px' if len(p['number']) == 3 else f'left:640px;top:676px;color:{INK};opacity:.75')}">{p.get('range','')}</div>
<div class="a line">{p['line']}</div>
<div class="a meta" style="{'left:707px;width:309px;padding-left:20px' if p.get('kunye') else ''}">{p.get('meta','')}<div style="display:flex;gap:16px;margin-top:{0 if not p.get('meta') else 12}px">{"".join(crest(t, 84 if p.get('kunye') else 46) for t in p.get("crests", []))}</div></div>
<div class="a folio nw">NO. {p.get('no','001')} · {p.get('date','')}</div>{kunye(p.get("kunye"))}
{f"""<div class="a tlcap nw">{tl.get('label','')}</div><div class="a tl"><div class="a tlbar"></div>{hot}{ticks}{marks}
  <div class="a M nw" style="left:{X(hot_a)}px;width:{X(hot_b) - X(hot_a)}px;top:-26px;text-align:center;font-size:16px;font-weight:700;color:{GREEN}">{tl.get('hot_label','')}</div></div>""" if goals else ""}
<div class="a reg" style="left:20px;top:760px"></div><div class="a reg" style="right:20px;top:760px"></div>
{ft(foto_src(p), i, n, INK)}"""
    return page(body, css, "#f3f1ea", ("0", ".07"))


# =====================================================================================
# 5 · PERDE ARKASI — KAPAK  "Arşivden çıkan hikâye": eski gazete kupürü, kâğıttan kesilmiş 2000, file, damga
# =====================================================================================
def perde_kapak(p=None, i=1, n=2):
    p = p or {"tag": "UEFA Kupası", "kicker": "BİLİYOR MUYDUN?", "year": "2000", "line": "Galatasaray, UEFA Kupası'nı kazanan ilk Türk takımı oldu.",
              "stamp": ["FİNAL", "17.05", "KOPENHAG"], "crest": "Galatasaray", "date": "17 MAYIS 2000 · KOPENHAG", "date_right": "UEFA KUPASI FİNALİ", "source": "UEFA arşivi"}
    st = p.get("stamp", ["", "", ""])
    css = f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}
.net{{inset:0;background:url({T['filek']}) center/cover;opacity:.06;mix-blend-mode:screen}}
.clip{{left:560px;top:118px;width:440px;transform:rotate(5deg);filter:drop-shadow(0 26px 30px rgba(0,0,0,.55));opacity:.96}}
.clip2{{left:-150px;top:1000px;width:360px;transform:rotate(-8deg);filter:drop-shadow(0 20px 24px rgba(0,0,0,.5));opacity:.45}}
.tape{{width:150px;height:44px;background:rgba(240,228,190,.72);box-shadow:0 2px 6px rgba(0,0,0,.2)}}
.yr{{left:46px;top:300px;font-size:430px;line-height:.82;letter-spacing:-.03em;
  background:linear-gradient(180deg,rgba(244,235,214,.98),rgba(226,212,178,.98)),url({T['kupur']});-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(10px 14px 0 rgba(6,40,24,.85)) drop-shadow(0 30px 40px rgba(0,0,0,.5))}}
.kick{{left:64px;top:160px;display:flex;align-items:center;gap:16px;color:{CREAM};font-weight:800;font-size:21px;letter-spacing:.26em}}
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
    body = f"""<div class="a bg"></div>{foto_kat(p, "yesil")}
<img class="a clip2" src="{T['kupur']}"><img class="a clip" src="{T['kupur']}">
<div class="a tape" style="left:720px;top:110px;transform:rotate(-6deg)"></div><div class="a tape" style="left:930px;top:770px;transform:rotate(14deg)"></div>
<div class="a net"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 30% 40%,transparent 30%,rgba(3,24,14,.55) 100%)"></div>
{hd("PERDE ARKASI", CREAM, CREAM, p.get("tag",""), CREAM, "#0d3a24", p.get("comps",[]))}
<div class="a kick nw"><b>ARŞİV</b>{p.get("kicker","BİLİYOR MUYDUN?")}</div>
<div class="a yr A nw" style="font-size:{430 if len(str(p['year'])) <= 4 else 300}px">{p['year']}</div>
<div class="a line S">{p['line']}</div>
<div class="a stamp"><small>{st[0]}</small><b class=A>{st[1]}</b><small>{st[2]}</small></div>
{f"""<img class=a src="{CR(p['crest'])}" style="left:64px;top:1010px;width:110px;height:110px;object-fit:contain;filter:drop-shadow(0 10px 20px rgba(0,0,0,.5))">""" if p.get('crest') and CR(p['crest']) else ""}
<div class="a date"><span class="A nw one">{p.get('date','')}</span><em class=nw>{p.get('date_right','')}</em></div>
{ft(foto_src(p), i, n, CREAM)}"""
    return page(body, css, "#0a3a22", ("1", ".07"))


# =====================================================================================
# 6 · PERDE ARKASI — İÇ  "Maç dosyası": arşiv kartları asimetrik, maç künyesi şeridi
# =====================================================================================
def perde_ic(p=None, i=2, n=2):
    items0 = [("0-0", "Arsenal'le 120 dakikada gol çıkmadı."), ("4-1", "Galatasaray kupayı penaltılarla aldı."),
             ("UZATMA", "Hagi uzatmada kırmızı kart gördü."), ("POPESCU", "Son penaltıyı Popescu gole çevirdi.")]
    p = p or {"tag": "UEFA Kupası", "kicker": "UEFA KUPASI FİNALİ", "title": "KOPENHAG", "match": {"h": "Galatasaray", "a": "Arsenal", "s": "0-0", "note": "17.05.2000 · PEN. 4-1"},
              "items": items0, "source": "UEFA arşivi"}
    items = [tuple(x) for x in p["items"]][:4]
    pos = [(64, 536, -2.2), (556, 572, 1.6), (64, 902, 1.2), (556, 938, -1.8)]
    cards = ""
    for k, ((big, txt), (x, y, r)) in enumerate(zip(items, pos)):
        fs = 120 if len(big) <= 3 else 86
        cards += (f'<div class="a card" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">'
                  f'<div class="no M">DOSYA 0{k + 1}</div><div class="big A nw one" style="font-size:{fs}px">{big}</div>'
                  f'<div class="tx">{txt}</div></div>')   # Buğra 23 Ara: kartlarda da düz (sans) font
    css = f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover;filter:brightness(.9)}}
.net{{inset:0;background:url({T['filek']}) center/cover;opacity:.05;mix-blend-mode:screen}}
.kick{{left:64px;top:156px;color:{CREAM};font-weight:800;font-size:21px;letter-spacing:.26em}}
.ttl{{left:56px;top:206px;font-size:150px;line-height:1;color:{CREAM};text-shadow:8px 10px 0 rgba(4,30,18,.8)}}
.match{{left:64px;right:64px;top:400px;height:84px;display:flex;align-items:center;gap:18px;background:rgba(244,235,214,.94);color:#0d3a24;padding:0 22px;
  box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.match span{{font-size:30px;font-weight:800}}
.match em{{font-style:normal;margin-left:auto;font-family:'IBM Plex Mono';font-size:18px;font-weight:600}}
.card{{width:460px;height:320px;background:url({T['kagit']}) center/cover;background-blend-mode:multiply;background-color:#efe4c8;color:#0d3a24;padding:26px 30px;
  box-shadow:0 22px 34px rgba(0,0,0,.45);border-top:10px solid {GREEN}}}
.card .no{{font-size:15px;letter-spacing:.2em;opacity:.7}}
.card .big{{line-height:1;margin:10px 0 12px;color:{NAVY}}}
.card .tx{{font-family:Inter,sans-serif;font-weight:600;font-size:29px;line-height:1.25;color:#1b2a22}}
.pin{{width:26px;height:26px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a8a,#a5121b);box-shadow:0 4px 6px rgba(0,0,0,.5)}}
"""
    m = p.get("match")
    match = (f'<div class="a match">{crest(m["h"], 58) if CR(m["h"]) else ""}<span class=nw>{m["h"]}</span><span class="A nw" style="font-size:40px">{m.get("s","")}</span>'
             f'<span class=nw>{m["a"]}</span>{crest(m["a"], 58) if CR(m["a"]) else ""}<em class=nw>{m.get("note","")}</em></div>') if m else ""
    if p.get("kunye"): match = kunye_koyu(p["kunye"][:3], 400, 3)   # maç yoksa künye şeridi (Buğra, 15 Ara: sayfayı etkin kullan)
    pins = "".join(f'<div class="a pin" style="left:{x + 216}px;top:{y - 12}px"></div>' for x, y, _ in pos)
    body = f"""<div class="a bg"></div>{foto_kat(p, "yesil")}<div class="a net"></div>
{hd("PERDE ARKASI", CREAM, CREAM, p.get("tag",""), CREAM, "#0d3a24", p.get("comps",[]))}
<div class="a kick nw">{p.get("kicker","")}</div>
<div class="a ttl A nw one">{p["title"]}</div>
{match}
{cards}{pins}
{ft(foto_src(p), i, n, CREAM)}"""
    return page(body, css, "#0a3a22", ("1", ".07"))


TUR = {"kapak": bulten_kapak, "dun": bulten_dun, "bugun": bulten_bugun, "ekran": dev_ekran, "perde_kapak": perde_kapak, "perde_ic": perde_ic}


TUR["son"] = lambda p, i, n: son(p, i, n)


def render_spec(spec_path, out):
    """Spec modu: {"pages":[{"type":"kapak|dun|bugun|bolum|ekran|perde_kapak|perde_ic", "name":..., ...}]} → out/NN-name.jpg"""
    import json
    S = json.load(open(spec_path)); out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    pages = S["pages"]; n = len(pages); files = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for i, p in enumerate(pages, 1):
            if p["type"] == "master":   # MASTER KAPAK (docs/kapak-sistemi.md) — carousel'in 1. sayfası
                import kapak; doc = kapak.html(p)
            else:
                doc = (TUR[p["type"]] if p["type"] != "bolum" else bolum)(p, i, n)
            pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(doc); pg.wait_for_timeout(300)
            pg.evaluate(FIT_JS)
            for w in pg.evaluate(CHECK_JS): print(f"UYARI {i}: {w}")
            f = out / f"{i:02d}-{p.get('name', p['type'])}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f); files.append(f)
        b.close()
    return files



def kunye_koyu(k, top, cols=3):
    """Koyu zeminli sayfalar için künye (Bülten/Perde): etiketli hücreler, sayfanın boş kalan altını doldurur."""
    if not k: return ""
    c = min(len(k), cols)
    hs = "".join(f'<div style="padding:16px 22px;border-left:4px solid {GREEN};background:rgba(4,10,30,.72)">'
                 f'<small style="display:block;font-weight:800;font-size:17px;letter-spacing:.22em;color:{GREEN}">{TR(a)}</small>'
                 f'<b style="display:block;margin-top:8px;font-weight:800;font-size:26px;line-height:1.2;color:#fff;white-space:nowrap">{b}</b></div>' for a, b in k)
    return f'<div class=a style="left:64px;right:64px;top:{top}px;display:grid;grid-template-columns:repeat({c},1fr);gap:12px">{hs}</div>'

# =====================================================================================
# BÜLTEN ÖZET / AJANDA ZEMİN SEÇENEKLERİ (Buğra, 18 Ara: "renkler çok çiğ… filigran yazıları değiştirelim… farklı öneriler sun")
# Her seçenek (aj=Ajanda mı) → (zemin css, üst katman html, satır css). Yazı filigranı YOK; mat, koyu tonlar; vektör (bulanıklık yok).
# =====================================================================================
import base64 as _b64
_GREN = "url(data:image/svg+xml;base64," + _b64.b64encode(
    b"<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
    b"<feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0'/></filter><rect width='220' height='220' filter='url(#n)'/></svg>").decode() + ")"


def _saha(renk, x=900, y=230):
    """İnce saha çizgileri (orta yuvarlak + orta çizgi + ceza sahası), sağ üstte; motif, yazı değil."""
    return (f'<svg class=a style="inset:0" width="1080" height="1350" viewBox="0 0 1080 1350"><g fill="none" stroke="{renk}" stroke-width="2">'
            f'<circle cx="{x}" cy="{y}" r="250"/><circle cx="{x}" cy="{y}" r="6" fill="{renk}"/><line x1="{x}" y1="-40" x2="{x}" y2="1390"/>'
            f'<rect x="{x + 190}" y="{y - 330}" width="400" height="660"/><rect x="{x - 1590}" y="{y + 640}" width="1000" height="560"/>'
            f'<path d="M {x - 590} {y + 640} A 160 160 0 0 0 {x - 590 + 0} {y + 1200}"/></g></svg>')


def zemin_A(aj):   # GECE YAYINI — derin mat ton, tek yumuşak ışık, ince gren
    z = "linear-gradient(170deg,#0F3A2C 0,#0B2A21 50%,#061712 100%)" if aj else "linear-gradient(170deg,#14224A 0,#0C1733 50%,#070D1F 100%)"
    isik = "rgba(46,204,113,.20)" if aj else "rgba(96,140,255,.22)"
    k = (f'<div class=a style="inset:0;background:radial-gradient(900px 640px at 85% 0%,{isik},transparent 65%)"></div>'
         f'<div class=a style="inset:0;background:{_GREN};opacity:.9"></div>'
         f'<div class=a style="left:64px;right:64px;top:1186px;height:2px;background:linear-gradient(90deg,{GREEN},transparent)"></div>')
    return z, k, ".it{background:rgba(255,255,255,.055) !important;border-left-color:" + GREEN + " !important}"


def zemin_B(aj):   # SAHA ÇİZGİSİ — mat ton + ince beyaz saha çizimi (futbol yayın grafiği dili)
    z = "linear-gradient(160deg,#123A2D 0,#0D2C22 60%,#081C16 100%)" if aj else "linear-gradient(160deg,#172A57 0,#101E40 60%,#0A132B 100%)"
    k = (f'<div class=a style="inset:0;background:radial-gradient(800px 600px at 90% 10%,rgba(255,255,255,.08),transparent 60%)"></div>'
         + _saha("rgba(255,255,255,.075)") + f'<div class=a style="inset:0;background:{_GREN};opacity:.6"></div>')
    return z, k, ".it{background:rgba(5,12,28,.62) !important;border-left-color:" + GREEN + " !important;backdrop-filter:none}"


def zemin_C(aj):   # PREMIUM GRADYAN — çok tonlu yumuşak geçiş (lacivert→mor-gece / koyu yeşil→petrol), gren
    if aj:
        z = "#0A231C"
        g = ("radial-gradient(1100px 800px at 100% 0%,#1D6B4E 0,transparent 60%),radial-gradient(900px 900px at 0% 100%,#0E4A5A 0,transparent 62%),"
             "radial-gradient(700px 500px at 30% 30%,#12382D 0,transparent 70%)")
    else:
        z = "#0A1230"
        g = ("radial-gradient(1100px 800px at 100% 0%,#2A3F8F 0,transparent 60%),radial-gradient(900px 900px at 0% 100%,#3A1E5E 0,transparent 62%),"
             "radial-gradient(700px 500px at 30% 30%,#14204A 0,transparent 70%)")
    k = f'<div class=a style="inset:0;background:{g}"></div><div class=a style="inset:0;background:{_GREN}"></div>'
    return z, k, ".it{background:rgba(255,255,255,.06) !important;border-left-color:" + GREEN + " !important;box-shadow:0 18px 40px rgba(0,0,0,.25)}"


def zemin_D(aj):   # DİKEY ŞERİT — solda koyu marka paneli + ince ızgara (skor tabelası / takvim dili), sağda mat zemin
    z = "#0C2A20" if aj else "#0D1938"
    panel = "#071A14" if aj else "#081029"
    k = (f'<div class=a style="left:0;top:0;bottom:0;width:30px;background:{GREEN}"></div>'
         f'<div class=a style="left:30px;top:0;bottom:0;width:10px;background:{panel}"></div>'
         f'<div class=a style="inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);'
         f'background-size:54px 54px;-webkit-mask-image:radial-gradient(1000px 900px at 100% 0%,#000,transparent 75%)"></div>'
         f'<div class=a style="inset:0;background:radial-gradient(700px 520px at 100% 0%,rgba(255,255,255,.07),transparent 70%)"></div>')
    return z, k, ".it{background:" + panel + "E6 !important;border-left-color:" + GREEN + " !important}"


ZEMIN = {"A": zemin_A, "B": zemin_B, "C": zemin_C, "D": zemin_D}


# ---- Çok sporlu zeminler (Buğra, 18 Ara: "sadece futbol kimliği istemiyorum… genel sporların tümünden mesajlar veren arka plan") ----
def _taban(aj):
    z = "linear-gradient(170deg,#0F3A2C 0,#0B2A21 50%,#061712 100%)" if aj else "linear-gradient(170deg,#14224A 0,#0C1733 50%,#070D1F 100%)"
    isik = "rgba(46,204,113,.16)" if aj else "rgba(96,140,255,.18)"
    return z, (f'<div class=a style="inset:0;background:radial-gradient(900px 640px at 85% 0%,{isik},transparent 65%)"></div>')


def _svg(ic, op=1, mask=""):
    m = f"-webkit-mask-image:{mask};" if mask else ""
    return (f'<svg class=a style="inset:0;opacity:{op};{m}" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none" '
            f'stroke="#fff" stroke-width="2.2" stroke-linecap="round">{ic}</svg>')


def zemin_E(aj):   # ÇOK SAHA — basketbol, tenis, futbol, atletizm, voleybol çizgileri tek kompozisyonda üst üste
    z, k = _taban(aj)
    ic = ('<g>'  # basketbol yarı sahası (sağ üst)
          '<rect x="800" y="-10" width="200" height="300"/><circle cx="900" cy="290" r="100"/><path d="M 640 -10 L 640 120 A 260 260 0 0 0 1160 120 L 1160 -10"/>'
          '<circle cx="900" cy="50" r="22"/></g>'
          '<g>'  # tenis kortu (sol alt, eğik)
          '<g transform="translate(-120 1010) rotate(-12)"><rect x="0" y="0" width="620" height="290"/><rect x="0" y="36" width="620" height="218"/>'
          '<line x1="310" y1="0" x2="310" y2="290"/><line x1="150" y1="36" x2="150" y2="254"/><line x1="470" y1="36" x2="470" y2="254"/>'
          '<line x1="150" y1="145" x2="470" y2="145"/></g></g>'
          '<g>'  # atletizm kulvarları (sağ alt)
          + "".join(f'<path d="M 1100 {900 + d} L 900 {900 + d} A {260 - d} {260 - d} 0 0 0 {900} {1420 - d}"/>' for d in (0, 34, 68, 102))
          + '</g>'
          '<g><circle cx="80" cy="560" r="150"/><line x1="80" y1="380" x2="80" y2="740"/></g>'  # futbol orta yuvarlağı (sol kenar)
          '<g><line x1="560" y1="660" x2="1100" y2="560" stroke-dasharray="2 14"/></g>')  # voleybol filesi izi
    k += _svg(ic, .075)
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.66) !important;border-left-color:" + GREEN + " !important}"


def _ikon_desen():
    """Küçük çizgi ikonlar: futbol, basketbol, voleybol, tenis topu, kupa, kronometre, damalı bayrak, raket — tekrar eden desen."""
    ik = [
        '<circle cx="0" cy="0" r="22"/><path d="M -7 -9 L 7 -9 L 11 4 L 0 12 L -11 4 Z"/>',                                   # futbol
        '<circle cx="0" cy="0" r="22"/><line x1="-22" y1="0" x2="22" y2="0"/><line x1="0" y1="-22" x2="0" y2="22"/>'
        '<path d="M -15 -16 Q -4 0 -15 16"/><path d="M 15 -16 Q 4 0 15 16"/>',                                                   # basketbol
        '<circle cx="0" cy="0" r="22"/><path d="M 0 0 Q 2 -14 -12 -18"/><path d="M 0 0 Q 14 6 20 -8"/><path d="M 0 0 Q -10 12 -2 22"/>',  # voleybol
        '<circle cx="0" cy="0" r="18"/><path d="M -14 -11 Q -4 0 -14 11"/><path d="M 14 -11 Q 4 0 14 11"/>',                    # tenis
        '<path d="M -14 -20 L 14 -20 L 12 0 Q 0 12 -12 0 Z"/><line x1="0" y1="6" x2="0" y2="16"/><line x1="-10" y1="18" x2="10" y2="18"/>'
        '<path d="M -14 -16 Q -24 -12 -18 -2"/><path d="M 14 -16 Q 24 -12 18 -2"/>',                                            # kupa
        '<circle cx="0" cy="3" r="19"/><line x1="0" y1="3" x2="0" y2="-8"/><line x1="0" y1="3" x2="8" y2="8"/><line x1="-5" y1="-22" x2="5" y2="-22"/>',  # kronometre
        '<line x1="-16" y1="-22" x2="-16" y2="22"/><rect x="-16" y="-22" width="32" height="20"/><line x1="0" y1="-22" x2="0" y2="-2"/>'
        '<line x1="-16" y1="-12" x2="16" y2="-12"/>',                                                                           # damalı bayrak
        '<ellipse cx="-4" cy="-6" rx="12" ry="16" transform="rotate(-30 -4 -6)"/><line x1="4" y1="8" x2="16" y2="22"/>',          # raket
    ]
    g = ""; n = 0
    for r in range(9):
        for c in range(7):
            x = 70 + c * 160 + (80 if r % 2 else 0); y = 60 + r * 150
            g += f'<g transform="translate({x} {y}) rotate({(-14, 10, -6, 16)[n % 4]})">{ik[n % len(ik)]}</g>'; n += 3
    return g


def zemin_F(aj):   # SPOR İKONLARI — çok ince, seyrek ikon deseni; üstte belirgin, aşağı doğru kaybolur
    z, k = _taban(aj)
    k += _svg(_ikon_desen(), .07, "linear-gradient(180deg,#000 0,rgba(0,0,0,.55) 45%,transparent 92%)")
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.7) !important;border-left-color:" + GREEN + " !important}"


def zemin_G(aj):   # PİST — bütün sporların ortak simgesi atletizm pisti kulvarları, sayfayı geniş bir kavisle sarar
    z, k = _taban(aj)
    ic = "".join(f'<rect x="{430 + d}" y="{-260 + d}" width="{1100 - 2 * d}" height="{1200 - 2 * d}" rx="{520 - d}"/>' for d in range(0, 8 * 30, 30))
    ic += '<line x1="1020" y1="260" x2="1080" y2="260" stroke-width="6"/>'
    k += _svg(ic, .085, "radial-gradient(1100px 1000px at 100% 10%,#000 40%,transparent 80%)")
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.66) !important;border-left-color:" + GREEN + " !important}"


ZEMIN.update({"E": zemin_E, "F": zemin_F, "G": zemin_G})


# ---- E türevleri (Buğra, 18 Ara: "e güzel gibi … alternatifler üret 3 tane") ----
def _sahalar(vurgu="#fff"):
    """E'nin saha çizgileri ayrı gruplar halinde: basketbol, tenis, atletizm, futbol, voleybol. vurgu: atletizm kulvarlarının rengi."""
    bas = ('<rect x="800" y="-10" width="200" height="300"/><circle cx="900" cy="290" r="100"/>'
           '<path d="M 640 -10 L 640 120 A 260 260 0 0 0 1160 120 L 1160 -10"/><circle cx="900" cy="50" r="22"/>')
    ten = ('<g transform="translate(-120 1010) rotate(-12)"><rect x="0" y="0" width="620" height="290"/><rect x="0" y="36" width="620" height="218"/>'
           '<line x1="310" y1="0" x2="310" y2="290"/><line x1="150" y1="36" x2="150" y2="254"/><line x1="470" y1="36" x2="470" y2="254"/>'
           '<line x1="150" y1="145" x2="470" y2="145"/></g>')
    pis = f'<g stroke="{vurgu}">' + "".join(f'<path d="M 1100 {900 + d} L 900 {900 + d} A {260 - d} {260 - d} 0 0 0 900 {1420 - d}"/>' for d in (0, 34, 68, 102)) + '</g>'
    fut = '<circle cx="80" cy="560" r="150"/><line x1="80" y1="380" x2="80" y2="740"/><circle cx="80" cy="560" r="5" fill="#fff"/>'
    vol = '<line x1="560" y1="660" x2="1100" y2="560" stroke-dasharray="2 14"/>'
    return bas, ten, pis, fut, vol


def zemin_E1(aj):  # E · VURGULU — aynı çizgiler biraz daha belirgin; atletizm kulvarları ve basketbol çemberi marka yeşilinde
    z, k = _taban(aj)
    bas, ten, pis, fut, vol = _sahalar(GREEN)
    k += _svg(bas.replace('r="22"/>', f'r="22" stroke="{GREEN}"/>') + ten + fut + vol, .10)
    k += _svg(pis, .32)
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.68) !important;border-left-color:" + GREEN + " !important}"


def zemin_E2(aj):  # E · PERSPEKTİF — sahalar yere yatırılmış gibi (3B zemin), alta doğru açılan derinlik ve ufuk ışığı
    z, k = _taban(aj)
    bas, ten, pis, fut, vol = _sahalar()
    ic = (f'<svg width="1080" height="1350" viewBox="0 0 1080 1350" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round">'
          f'{bas}{ten}{pis}{fut}{vol}<rect x="-200" y="-200" width="1480" height="1750"/>'
          + "".join(f'<line x1="{x}" y1="-200" x2="{x}" y2="1550" stroke-opacity=".5"/>' for x in range(-200, 1300, 180)) + '</svg>')
    k += (f'<div class=a style="inset:0;perspective:900px;overflow:hidden">'
          f'<div style="position:absolute;left:-200px;top:380px;width:1480px;height:1600px;transform:rotateX(52deg);transform-origin:50% 0;opacity:.2">{ic}</div></div>')
    isik = "rgba(46,204,113,.22)" if aj else "rgba(120,160,255,.22)"
    k += f'<div class=a style="left:0;right:0;top:420px;height:260px;background:radial-gradient(700px 140px at 50% 50%,{isik},transparent 70%)"></div>'
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.70) !important;border-left-color:" + GREEN + " !important}"


def zemin_E3(aj):  # E · TEKNİK ÇİZİM — aynı sahalar mimari/teknik plan gibi: ince ızgara, kesikli yardımcı çizgiler, ölçü işaretleri
    z, k = _taban(aj)
    bas, ten, pis, fut, vol = _sahalar()
    olcu = ('<g stroke-width="1.4"><line x1="640" y1="330" x2="1160" y2="330"/><line x1="640" y1="318" x2="640" y2="342"/><line x1="1160" y1="318" x2="1160" y2="342"/>'
            '<line x1="40" y1="380" x2="40" y2="740"/><line x1="28" y1="380" x2="52" y2="380"/><line x1="28" y1="740" x2="52" y2="740"/>'
            '<circle cx="900" cy="290" r="140" stroke-dasharray="4 10"/><circle cx="80" cy="560" r="200" stroke-dasharray="4 10"/>'
            '<line x1="0" y1="290" x2="1080" y2="290" stroke-dasharray="2 12"/><line x1="900" y1="0" x2="900" y2="1350" stroke-dasharray="2 12"/></g>')
    k += (f'<div class=a style="inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),'
          f'linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:36px 36px"></div>')
    k += _svg(bas + ten + pis + fut + vol + olcu, .11)
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.6"></div>'
    return z, k, ".it{background:rgba(5,12,28,.72) !important;border-left-color:" + GREEN + " !important}"


ZEMIN.update({"E1": zemin_E1, "E2": zemin_E2, "E3": zemin_E3})


# ---- E türevleri 2. tur (Buğra, 18 Ara: "başka") ----
def zemin_E4(aj):  # NEON — saha çizgileri arena ışığı gibi parlıyor (ince çizgi + yumuşak hale), sağ yarıda yoğun, sola doğru söner
    z, k = _taban(aj)
    bas, ten, pis, fut, vol = _sahalar()
    renk = GREEN if aj else "#6FA8FF"
    ic = bas + ten + pis + fut + vol
    mask = "linear-gradient(100deg,transparent 0,rgba(0,0,0,.35) 35%,#000 75%)"
    k += (f'<svg class=a style="inset:0;-webkit-mask-image:{mask}" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none" '
          f'stroke="{renk}" stroke-linecap="round"><defs><filter id="hale" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs>'
          f'<g stroke-width="7" opacity=".28" filter="url(#hale)">{ic}</g><g stroke-width="2" opacity=".55">{ic}</g></svg>')
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.6"></div>'
    return z, k, ".it{background:rgba(5,12,28,.74) !important;border-left-color:" + GREEN + " !important}"


def zemin_E5(aj):  # BANTLAR — sayfa çapraz bantlara bölünür; her bantta başka bir sporun çizgileri, bantlar arasında hafif ton farkı
    z, k = _taban(aj)
    bas, ten, pis, fut, vol = _sahalar()
    bantlar = ""
    for i, (y, ic) in enumerate([(-200, bas), (240, fut + vol), (680, ten), (1120, pis)]):
        ton = ".035" if i % 2 else "0"
        bantlar += (f'<div class=a style="left:-300px;top:{y}px;width:1700px;height:440px;transform:rotate(-10deg);overflow:hidden;'
                    f'background:rgba(255,255,255,{ton});border-top:1px solid rgba(255,255,255,.08)">'
                    f'<svg style="position:absolute;left:300px;top:{-y}px;transform:rotate(10deg);transform-origin:540px {y + 220}px;opacity:.09" width="1080" height="1350" '
                    f'viewBox="0 0 1080 1350" fill="none" stroke="#fff" stroke-width="2.4">{ic}</svg></div>')
    k += f'<div class=a style="inset:0;overflow:hidden">{bantlar}</div>'
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.6"></div>'
    return z, k, ".it{background:rgba(5,12,28,.72) !important;border-left-color:" + GREEN + " !important}"


def zemin_E6(aj):  # DEV TOPLAR — futbol, basketbol, tenis ve voleybol toplarının dev dış hatları sayfa kenarlarından taşar (amblem gibi)
    z, k = _taban(aj)
    fut = ('<g transform="translate(980 170)"><circle r="300"/><path d="M -60 -80 L 60 -80 L 95 30 L 0 100 L -95 30 Z"/>'
           '<line x1="-60" y1="-80" x2="-120" y2="-250"/><line x1="60" y1="-80" x2="120" y2="-250"/><line x1="95" y1="30" x2="280" y2="60"/>'
           '<line x1="-95" y1="30" x2="-280" y2="60"/><line x1="0" y1="100" x2="0" y2="295"/></g>')
    bas = ('<g transform="translate(60 1180)"><circle r="330"/><line x1="-330" y1="0" x2="330" y2="0"/><line x1="0" y1="-330" x2="0" y2="330"/>'
           '<path d="M -230 -235 Q -60 0 -230 235"/><path d="M 230 -235 Q 60 0 230 235"/></g>')
    ten = '<g transform="translate(-40 300)"><circle r="170"/><path d="M -120 -120 Q 0 0 -120 120"/><path d="M 120 -120 Q 0 0 120 120"/></g>'
    vol = ('<g transform="translate(1040 1060)"><circle r="230"/><path d="M 0 0 Q 20 -140 -120 -190"/><path d="M 0 0 Q 140 60 200 -80"/>'
           '<path d="M 0 0 Q -100 120 -20 225"/></g>')
    k += _svg(fut + bas + ten + vol, .08)
    k += f'<div class=a style="inset:0;background:{_GREN};opacity:.7"></div>'
    return z, k, ".it{background:rgba(5,12,28,.68) !important;border-left-color:" + GREEN + " !important}"


ZEMIN.update({"E4": zemin_E4, "E5": zemin_E5, "E6": zemin_E6})


# =====================================================================================
# BÜLTEN İÇ SAYFALARI — EDİTORYAL TASARIM (Buğra, 18 Ara: "premium spor medya … kart/kutu görünümü istemiyorum")
# Veri yapısı DEĞİŞMEZ: icerik[] = {t, logo[], label, d} (+ isteğe bağlı "buyuk": büyük rakam/derece, "onemli": true).
# Skor, saat, gün ve organizasyon bu alanlardan ayrıştırılır; skorsuz içerik (rekor, derece, transfer, kura) da desteklenir.
# =====================================================================================
import re as _re
NAVY_GECE = "#08152F"; MARKA_LAC = "#1E3A8A"; KREM = "#EFE6D2"
_SKOR = _re.compile(r"^(.*?)\s+(\d{1,3})\s*[-–]\s*(\d{1,3})\s+(.*)$")
_KANAL = _re.compile(r"beIN|S Sport|TRT|TV8|Exxen|Tivibu|DAZN|Eurosport|ATV|Show|Kanal D|A Spor|Spor Smart|HT Spor|NBA TV|tabii|TOD", _re.I)
def _ttl_yesil(b):
    """Başlığın son kelimesi Forkas yeşili (Buğra, 18 Ara gece): GÜNDEM <yeşil>RAPORU</yeşil>."""
    w = TR(b).split(" ")
    return w[0] if len(w) == 1 else f'{" ".join(w[:-1])} <em style="font-style:normal;color:{GREEN}">{w[-1]}</em>'


_SAAT = _re.compile(r"^(\d{1,2}[.:]\d{2})\s*·\s*(.*)$")


def _skor(t):
    m = _SKOR.match(t or "")
    return (m.group(1).strip(), m.group(2), m.group(3), m.group(4).strip()) if m else None


def _toplar(op=.06):
    """E6 'dev toplar' çizgileri — üç sayfanın ortak, çok sporlu imzası (çok silik)."""
    ic = ('<g transform="translate(990 150)"><circle r="300"/><path d="M -60 -80 L 60 -80 L 95 30 L 0 100 L -95 30 Z"/>'
          '<line x1="-60" y1="-80" x2="-120" y2="-250"/><line x1="60" y1="-80" x2="120" y2="-250"/><line x1="95" y1="30" x2="280" y2="60"/>'
          '<line x1="-95" y1="30" x2="-280" y2="60"/><line x1="0" y1="100" x2="0" y2="295"/></g>'
          '<g transform="translate(40 1260)"><circle r="320"/><line x1="-320" y1="0" x2="320" y2="0"/><line x1="0" y1="-320" x2="0" y2="320"/>'
          '<path d="M -225 -228 Q -60 0 -225 228"/><path d="M 225 -228 Q 60 0 225 228"/></g>')
    return (f'<svg class=a style="inset:0;opacity:{op}" width="1080" height="1350" viewBox="0 0 1080 1350" fill="none" stroke="#fff" '
            f'stroke-width="2.2">{ic}</svg>')


def _zemin(p, mod):
    """Ortak ışık dili: gece laciverti taban, sağ üstten soğuk projektör ışığı, alttan marka laciverti; isteğe bağlı fotoğraf (üst bölge)."""
    u = uri(R / "brand" / "foto" / p["foto"]) if p.get("foto") else None
    foto = ""
    if u:
        foto = (f'<div class=a style="left:0;top:0;width:1080px;height:640px;background:url({u}) center/cover;filter:grayscale(1) contrast(1.15) brightness(.9);'
                f'opacity:.42;mix-blend-mode:luminosity;-webkit-mask-image:linear-gradient(180deg,#000 0,rgba(0,0,0,.6) 45%,transparent 100%)"></div>')
    isik2 = "rgba(46,204,113,.16)" if mod == "takvim" else "rgba(30,58,138,.55)"
    return (f'<div class=a style="inset:0;background:linear-gradient(180deg,#0F2152 0,{NAVY_GECE} 46%,#060F24 100%)"></div>{foto}'
            f'<div class=a style="inset:0;background:radial-gradient(900px 620px at 92% 0%,rgba(120,160,255,.30),transparent 62%),'
            f'radial-gradient(900px 700px at 0% 100%,{isik2},transparent 64%)"></div>{_toplar()}'
            f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(8,21,47,.55) 0,rgba(8,21,47,.1) 26%,transparent 60%)"></div>')


_ORTAK_CSS = f"""
.kick{{left:64px;top:146px;display:flex;align-items:center;gap:14px;color:{GREEN};font-weight:800;font-size:21px;letter-spacing:.24em}}
.kick b{{width:44px;height:4px;background:{GREEN}}}
.ttl{{left:64px;top:194px;font-family:Anton;font-size:112px;line-height:1;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.45)}}
.say{{right:64px;top:262px;text-align:right;font-family:'IBM Plex Mono';font-size:17px;letter-spacing:.14em;color:rgba(255,255,255,.62);line-height:1.5}}
.say b{{display:block;font-family:Anton;font-size:46px;letter-spacing:0;color:#fff;line-height:1}}
.cz{{left:64px;right:64px;top:344px;height:2px;background:linear-gradient(90deg,{GREEN} 0,{GREEN} 120px,rgba(255,255,255,.16) 120px,rgba(255,255,255,.04))}}
.org{{font-weight:800;font-size:17px;letter-spacing:.22em;color:{GREEN};text-transform:uppercase}}
"""


def rapor(p, i, n):
    """GÜNDEM RAPORU (ton "skor"): 1. madde manşet (yayın bandı + dev skor/rakam), diğerleri dergi listesi (çizgiyle ayrılır, kutu yok)."""
    its = [x for x in p.get("icerik", []) if isinstance(x, dict)]
    lead, rest = (its[0], its[1:]) if its else ({}, [])
    def lg(t, s, ring="#fff"): return crest(t, s, ring) if CR(t) else ""
    # --- manşet bloğu
    sk = _skor(lead.get("t", "")); lgs = lead.get("logo", [])
    if sk:
        h, hs, as_, a = sk
        ana = (f'<div class=ld-sk><div class=lt>{lg(lgs[0] if lgs else "", 112)}<span class="nw one">{h}</span></div>'
               f'<div class=sc>{hs}<em>–</em>{as_}</div>'
               f'<div class=lt>{lg(lgs[1] if len(lgs) > 1 else "", 112)}<span class="nw one">{a}</span></div></div>')
    else:
        big = lead.get("buyuk")
        ana = (f'<div class=ld-tx>{"".join(lg(x, 96) for x in lgs)}<div><b class="one">{lead.get("t", "")}</b></div>'
               f'{f"<span class=bk>{big}</span>" if big else ""}</div>')
    ld = (f'<div class="a ld"><div class=ldh><span class="org nw">{lead.get("label", "")}</span><i></i></div>{ana}'
          f'{f"<div class=ldd>{lead.get(chr(100))}</div>" if lead.get("d") else ""}</div>')
    # --- ikincil liste
    k = len(rest)
    rh = 168 if k <= 2 else 150 if k == 3 else max(96, 600 // max(k, 1))
    ldh = max(300, min(470, 1236 - 372 - 24 - k * rh)); top = 372 + ldh + 24
    fs = 40 if rh >= 140 else 34 if rh >= 112 else 29
    rows = ""
    for j, x in enumerate(rest, 2):
        s2 = _skor(x.get("t", "")); xl = x.get("logo", [])
        if s2:
            ad = f'{s2[0]} <em>–</em> {s2[3]}'; sag = f'{s2[1]}<small>–</small>{s2[2]}'
        else:
            ad = x.get("t", ""); sag = x.get("buyuk", "")
        cr = "".join(lg(t, int(rh * .40), "#fff") for t in xl)
        uz = len(_re.sub(r"<[^>]+>", "", ad)) + len(_re.sub(r"<[^>]+>", "", str(sag))) * 1.6
        fsx = max(24, min(fs, int(fs * 29 / uz))) if uz > 29 else fs
        rows += (f'<div class=rw style="height:{rh}px"><div class=rc>{cr}</div>'
                 f'<div class=rt><span class="org nw">{x.get("label", "")}</span><b class="nw one" style="font-size:{fsx}px">{ad}</b>'
                 f'{f"<span class=rd>{x.get(chr(100))}</span>" if x.get("d") else ""}</div>'
                 f'{f"<div class=rs>{sag}</div>" if sag else ""}</div>')
    css = _ORTAK_CSS + f"""
.ld{{left:0;right:0;top:372px;height:{ldh}px;padding:26px 64px 0;
 background:linear-gradient(90deg,rgba(30,58,138,0) 0,rgba(30,58,138,.38) 18%,rgba(30,58,138,.38) 82%,rgba(30,58,138,0) 100%)}}
.ld:before,.ld:after{{content:"";position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.28),transparent)}}
.ld:before{{top:0}}.ld:after{{bottom:0}}
.ldh{{display:flex;align-items:center;gap:18px}}.ldh i{{flex:1;height:1px;background:rgba(255,255,255,.18)}}
.no{{font-family:'IBM Plex Mono';font-size:17px;color:rgba(255,255,255,.55);letter-spacing:.1em}}
.ld-sk{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;margin-top:{max(18, (ldh - 330) // 2)}px;gap:18px}}
.ld-sk .lt{{display:flex;flex-direction:column;align-items:center;gap:16px;min-width:0}}
.ld-sk .lt span{{color:#fff;font-weight:800;font-size:30px;letter-spacing:.01em;max-width:300px}}
.sc{{font-family:Anton;font-size:178px;line-height:.9;letter-spacing:-.01em;padding:0 8px;
 background:linear-gradient(176deg,#fff 0,#e9eef8 38%,#9fb0cf 52%,#fff 64%,#c9d3e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 18px 30px rgba(0,0,0,.5))}}
.sc em{{font-style:normal;color:{GREEN};-webkit-text-fill-color:{GREEN};margin:0 .06em}}
.ld-tx{{display:flex;align-items:center;gap:26px;margin-top:34px}}.ld-tx b{{display:block;color:#fff;font-family:Anton;font-size:76px;line-height:1.02}}
.ld-tx .bk{{margin-left:auto;font-family:Anton;font-size:120px;color:{GREEN}}}
.ldd{{margin-top:22px;text-align:center;color:{KREM};font-weight:600;font-size:25px;letter-spacing:.01em;opacity:.92}}
.lst{{left:64px;right:64px;top:{top}px;display:flex;flex-direction:column}}
.rw{{display:flex;align-items:center;gap:22px;border-bottom:1px solid rgba(255,255,255,.12);position:relative}}
.rw:last-child{{border-bottom:0}}
.ix{{font-family:'IBM Plex Mono';font-size:17px;color:{GREEN};letter-spacing:.08em;width:30px;flex:none;align-self:flex-start;margin-top:{int(rh * .26)}px}}
.rc{{display:flex;gap:8px;flex:none}}
.rt{{display:flex;flex-direction:column;gap:6px;min-width:0;flex:1}}
.rt b{{color:#fff;font-weight:800;line-height:1.08}}.rt b em{{font-style:normal;color:rgba(255,255,255,.45);font-weight:600}}
.rd{{color:rgba(239,230,210,.78);font-weight:600;font-size:21px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.rs{{flex:none;font-family:Anton;font-size:{int(rh * .52)}px;line-height:1;color:#fff;letter-spacing:.01em;padding-left:18px;border-left:2px solid {GREEN}}}
.rs small{{font-size:.6em;color:{GREEN};margin:0 .08em;vertical-align:.2em}}
"""
    say = len(its)
    body = f"""{_zemin(p, "rapor")}
{hd("BÜLTEN", GREEN, "#fff", p.get("tag", ""), "#fff", NAVY2, p.get("comps", []))}
{f'<div class="a kick nw"><b></b>{p["kicker"]}</div>' if p.get("kicker") else ""}
<div class="a ttl A nw one">{_ttl_yesil(p['baslik'])}</div>
<div class="a cz"></div>
{ld if its else ""}<div class="a lst">{rows}</div>
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, NAVY_GECE, ("1", ".05"))


def takvim(p, i, n):
    """SPOR TAKVİMİ (ton "ajanda"): günlere göre gruplanmış yayın rehberi — sol saat sütunu, dikey zaman çizgisi,
    maçlarda iki logo + eşleşme, maç dışı etkinliklerde (kura, yarış, turnuva) tür etiketi; ilk etkinlik (ya da "onemli") öne çıkar."""
    its = [x for x in p.get("icerik", []) if isinstance(x, dict)]
    gun = []
    for x in its:
        lb = x.get("label", ""); g, _, org = lb.partition("·")
        g, org = g.strip(), org.strip() or g.strip()
        if not gun or gun[-1][0] != g: gun.append((g, []))
        gun[-1][1].append((x, org))
    ne = len(its); ng = len(gun); top = 376; avail = 1238 - top
    gh = 58; eh = min(128, (avail - ng * gh) // max(ne, 1)); fs = 36 if eh >= 116 else 31 if eh >= 100 else 27
    def lg(t, s): return crest(t, s, "#fff") if CR(t) else ""
    html = ""; ilk = True
    for g, xs in gun:
        bugun = g.lower().startswith(("bu ", "bugün"))
        html += (f'<div class="gh{" on" if bugun else ""}" style="height:{gh}px"><span class=gn>{TR(g)}</span><i></i>'
                 f'</div>')
        for x, org in xs:
            m = _SAAT.match(x.get("t", "")); saat, ad = (m.group(1), m.group(2)) if m else ("", x.get("t", ""))
            mac = " – " in ad or " - " in ad
            on = x.get("onemli") or ilk; ilk = False
            if mac:
                ta, _, tb = ad.replace(" - ", " – ").partition(" – ")
                ad_h = f'{ta}<em>–</em>{tb}'
            else:
                ad_h = ad
            tur = x.get("tur") or ""
            cr = "".join(lg(t, int(eh * .42)) for t in x.get("logo", []))
            kanal = x.get("d", "")
            html += (f'<div class="etk{" on" if on else ""}" style="height:{eh}px"><div class=sa>{saat}</div><div class=dt><i></i></div>'
                     f'<div class=cr>{cr}</div><div class=tx><span class="org nw">{org}{f" <u>{tur}</u>" if tur else ""}</span>'
                     f'<b class="nw one" style="font-size:{fs}px">{ad_h}</b>'
                     f'{f"<span class={chr(34)}kn{" tv" if _KANAL.search(kanal) else ""}{chr(34)}>{kanal}</span>" if kanal else ""}</div></div>')
    css = _ORTAK_CSS + f"""
.tk{{left:64px;right:64px;top:{top}px;display:flex;flex-direction:column}}
.gh{{display:flex;align-items:center;gap:18px}}
.gh .gn{{font-family:Anton;font-size:34px;letter-spacing:.03em;color:#fff}}
.gh.on .gn{{color:{NAVY_GECE};background:{GREEN};padding:2px 14px 0}}
.gh i{{flex:1;height:1px;background:rgba(255,255,255,.2)}}
.gh .gc{{font-family:'IBM Plex Mono';font-size:15px;letter-spacing:.12em;color:rgba(255,255,255,.5)}}
.etk{{display:flex;align-items:center;gap:0;position:relative}}
.etk .sa{{width:150px;flex:none;font-family:Anton;font-size:52px;line-height:1;color:#fff;letter-spacing:.01em}}
.etk.on .sa{{color:{GREEN}}}
.etk .dt{{width:34px;align-self:stretch;flex:none;position:relative}}
.etk .dt:before{{content:"";position:absolute;left:16px;top:0;bottom:0;width:2px;background:rgba(255,255,255,.14)}}
.etk .dt i{{position:absolute;left:10px;top:50%;margin-top:-7px;width:14px;height:14px;border-radius:50%;background:{NAVY_GECE};border:2px solid rgba(255,255,255,.55)}}
.etk.on .dt i{{background:{GREEN};border-color:{GREEN};box-shadow:0 0 0 6px rgba(46,204,113,.18)}}
.etk .cr{{display:flex;gap:8px;flex:none;margin:0 22px 0 18px}}
.etk .tx{{display:flex;flex-direction:column;gap:5px;min-width:0;flex:1}}
.etk .tx b{{color:#fff;font-weight:800;line-height:1.08}}.etk .tx b em{{font-style:normal;color:rgba(255,255,255,.45);font-weight:600;margin:0 .25em}}
.etk .org u{{text-decoration:none;color:{NAVY_GECE};background:{KREM};padding:1px 8px;margin-left:8px;letter-spacing:.16em}}
.etk .kn{{color:rgba(239,230,210,.8);font-weight:700;font-size:20px;letter-spacing:.04em;display:flex;align-items:center;gap:8px}}
.etk .kn.tv:before{{content:"";width:16px;height:11px;border:2px solid currentColor;border-radius:2px;opacity:.8}}
.etk.on:after{{content:"";position:absolute;left:-64px;top:10%;bottom:10%;width:6px;background:{GREEN}}}
"""
    body = f"""{_zemin(p, "takvim")}
{hd("BÜLTEN", GREEN, "#fff", p.get("tag", ""), "#fff", NAVY2, p.get("comps", []))}
{f'<div class="a kick nw"><b></b>{p["kicker"]}</div>' if p.get("kicker") else ""}
<div class="a ttl A nw one">{_ttl_yesil(p['baslik'])}</div>
<div class="a cz"></div>
<div class="a tk">{html}</div>
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, NAVY_GECE, ("1", ".05"))


def bolum(p, i, n):
    if p.get("ton") == "skor": return rapor(p, i, n)       # 18 Ara: editoryal Gündem Raporu
    if p.get("ton") == "ajanda": return takvim(p, i, n)    # 18 Ara: editoryal Spor Takvimi
    """Bölüm ayıracı (Dünün Özeti / Günün Menüsü). Buğra, 13 Ara 21:55: sayfa verimli kullanılır (satırlar sayfayı doldurur),
    başlık diğer sayfalarla aynı (Anton, BÜYÜK HARF, beyaz, tek satır), her satırda logo (takım/organizasyon; yalnız kütüphanede varsa).
    icerik[]: {"t": ana satır, "logo": [..], "label": küçük yeşil üst satır, "d": küçük ayrıntı} — ton a=açık, b=koyu."""
    tone = "rgba(30,64,150,.62)" if p.get("ton", "a") == "a" else "rgba(4,10,30,.80)"
    # 18 Ara (Buğra: "arka plan renkleri değişsin"): ton "skor" = kapağın alt yarısıyla aynı gece laciverti (geçmiş: sonuçlar);
    # ton "ajanda" = marka yeşili (gelecek: kapaktaki yeşil "bu akşam" şeridinin devamı), satırlar koyu lacivert.
    ozel = p.get("ton") in ("skor", "ajanda"); aj = p.get("ton") == "ajanda"
    zemin = ("linear-gradient(165deg,#25D366 0,#1DB954 45%,#11843F 100%)" if aj else "linear-gradient(165deg,#0E2560 0,#0B1F4D 45%,#050C24 100%)")
    # 18 Ara (Buğra: "arka planlar biraz fazla düz kaldı… şık, profesyonel"): yayın grafiği dokusu — ışık hüzmesi, ince çizgi deseni,
    # dev dış hatlı filigran ve eğik vurgu bandı. Hepsi CSS (vektör), bulanıklık yok; satırların okunurluğunu bozmaz.
    def doku():
        if not ozel: return ""
        fil = TR(p.get("filigran") or ("FİKSTÜR" if aj else "SKOR"))
        if aj:
            return (f'<div class=a style="inset:0;background:radial-gradient(900px 620px at 88% 8%,rgba(255,255,255,.28),transparent 60%),'
                    f'radial-gradient(800px 700px at 0% 100%,rgba(6,60,30,.45),transparent 65%)"></div>'
                    f'<div class=a style="inset:0;background-image:radial-gradient(rgba(6,40,20,.22) 1.6px,transparent 1.8px);background-size:22px 22px;'
                    f'-webkit-mask-image:linear-gradient(200deg,#000 0,transparent 55%)"></div>'
                    f'<div class=a style="left:-120px;top:1090px;width:1500px;height:120px;background:rgba(6,40,20,.16);transform:rotate(-8deg)"></div>'
                    f'<div class=a style="left:-120px;top:1150px;width:1500px;height:10px;background:rgba(255,255,255,.35);transform:rotate(-8deg)"></div>'
                    f'<div class="a nw" style="right:-30px;top:40px;font-family:Anton;font-size:250px;line-height:1;color:transparent;'
                    f'-webkit-text-stroke:2px rgba(255,255,255,.22);letter-spacing:.01em">{fil}</div>')
        return (f'<div class=a style="inset:0;background:radial-gradient(1000px 700px at 92% 4%,rgba(46,110,255,.38),transparent 62%),'
                f'radial-gradient(700px 600px at 0% 100%,rgba(37,211,102,.12),transparent 65%)"></div>'
                f'<div class=a style="inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 2px,transparent 2px 16px);'
                f'-webkit-mask-image:linear-gradient(180deg,#000 0,rgba(0,0,0,.35) 60%,#000 100%)"></div>'
                f'<div class=a style="left:-120px;top:1100px;width:1500px;height:120px;background:rgba(30,58,138,.35);transform:rotate(-8deg)"></div>'
                f'<div class=a style="left:-120px;top:1160px;width:1500px;height:8px;background:{GREEN};opacity:.85;transform:rotate(-8deg)"></div>'
                f'<div class="a nw" style="right:-30px;top:40px;font-family:Anton;font-size:250px;line-height:1;color:transparent;'
                f'-webkit-text-stroke:2px rgba(255,255,255,.08);letter-spacing:.01em">{fil}</div>')
    vurgu = INK if aj else GREEN
    zs = p.get("zemin") if ozel else None
    if zs: zemin, katman_z, ek_z = ZEMIN[zs](aj); vurgu = GREEN
    def lg(t): return crest(t, 60, "#fff") if CR(t) else ""
    items = "".join(
        f'<div class=it><div class=lgs>{"".join(lg(t) for t in (x.get("logo", []) if isinstance(x, dict) else []))}</div><div class=tx>'
        + (f'<small class=nw>{x["label"]}</small>' if isinstance(x, dict) and x.get("label") else "")
        + f'<b class="nw one">{x["t"] if isinstance(x, dict) else x}</b>'
        + (f'<span class=nw>{x["d"]}</span>' if isinstance(x, dict) and x.get("d") else "") + '</div></div>'
        for x in p.get("icerik", []))
    k = len(p.get("icerik", []))
    rh = 124 if k >= 5 else 200 if k == 4 else 250              # az satırda satırlar büyür, blok dikeyde ortalanır (boş yarım sayfa yok)
    kn = p.get("kunye") or []
    kh = 0 if not kn else 40 + ((len(kn) + 2) // 3) * 112
    blk = 150 + 40 + k * rh + (k - 1) * 20 + kh
    y0 = 206 if k >= 5 else max(206, 170 + (1200 - 170 - blk) // 2)
    ky = y0 + 152 + k * rh + (k - 1) * 20 + 40
    css = f"""
.bg{{inset:0;background:{zemin if ozel else f"url({T['stad2']}) center/cover"}}}.tn{{inset:0;background:{"transparent" if ozel else tone}}}
.ttl{{top:{y0}px !important}}.kick{{top:{y0 - 56}px !important}}
.its{{top:{y0 + 152}px !important;bottom:auto !important;height:{k * rh + (k - 1) * 20}px;gap:20px !important}}
.it{{max-height:none !important}}
.it b{{font-size:{36 if k >= 5 else 44}px !important}}.it span{{font-size:{23 if k >= 5 else 27}px !important}}
.kick{{left:64px;top:168px;display:flex;align-items:center;gap:14px;color:{vurgu};font-weight:800;font-size:22px;letter-spacing:.22em}}
.kick b{{width:44px;height:4px;background:{vurgu}}}
.ttl{{left:64px;top:206px;font-size:112px;line-height:1;color:#fff}}
.its{{left:64px;right:64px;top:358px;bottom:150px;display:flex;flex-direction:column;gap:14px}}
.it{{flex:1;max-height:190px;display:flex;align-items:center;gap:22px;padding:0 28px;background:rgba(6,14,40,.84);border-left:10px solid {GREEN};
 clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%);min-height:0}}
.it .lgs{{display:flex;gap:10px;flex:none}}
.it .tx{{display:flex;flex-direction:column;gap:6px;min-width:0}}
.it small{{color:{GREEN};font-weight:800;font-size:18px;letter-spacing:.2em;text-transform:uppercase}}
.it b{{color:#fff;font-weight:800;font-size:36px;line-height:1.1}}
.it span{{color:rgba(255,255,255,.78);font-weight:600;font-size:23px;overflow:hidden;text-overflow:ellipsis}}
"""
    ek = ""
    if aj: ek = ".it{{background:rgba(6,14,40,.92) !important;border-left-color:#fff !important;box-shadow:0 14px 30px rgba(0,0,0,.25)}}".replace("{{", "{").replace("}}", "}")
    if p.get("ton") == "skor": ek = ".it{background:rgba(255,255,255,.07) !important}"
    if zs: ek = ek_z
    css += ek
    body = f"""<div class="a bg"></div>{(katman_z if zs else doku()) if ozel else foto_kat(p, "lacivert")}<div class="a tn"></div>
{hd("BÜLTEN", vurgu, "#fff", p.get("tag", ""), "#fff", NAVY2, p.get("comps", []))}
{f'<div class="a kick nw"><b></b>{p["kicker"]}</div>' if p.get("kicker") else ""}
<div class="a ttl A nw one">{TR(p['baslik'])}</div><div class="a its">{items}</div>{kunye_koyu(kn, ky)}
{ft(foto_src(p), i, n, "#fff")}"""
    return page(body, css, "#081a44")



# =====================================================================================
# SON SAYFA (kapanış) — Buğra, 15 Ara: baskın TAKİP ET + posta özel tek satır (slogan) + tüm eylemler yan yana rozet
# (BEĞEN · YORUM YAP · KAYDET · PAYLAŞ · BİLDİRİMLERİ AÇ). Ortak dil: üst-sol logo başlığı, Anton + Inter, yeşil çizgi ikonlar,
# altta @FORKASARENA / "via @forkasapp". Köşeye göre kompozisyon: bulten lacivert, ekran beyaz + lacivert blok, perde yeşil arşiv.
# =====================================================================================
_IK = {
    "kalp": '<path d="M12 20.5s-7.2-4.4-9.2-8.8C1.4 8.4 3.4 4.8 6.9 4.8c2 0 3.6 1.1 4.3 2.6h1.6c.7-1.5 2.3-2.6 4.3-2.6 3.5 0 5.5 3.6 4.1 6.9-2 4.4-9.2 8.8-9.2 8.8z"/>',
    "yorum": '<path d="M20.5 11.2a8.3 8.3 0 0 1-12.2 7.3L3.5 20l1.4-4.5a8.3 8.3 0 1 1 15.6-4.3z"/>',
    "kaydet": '<path d="M6.5 3.5h11v17l-5.5-4.6-5.5 4.6z"/>',
    "paylas": '<path d="M21 3.5 10 14M21 3.5l-6.5 17-4.5-6.5-6.5-4.5z"/>',
    "zil": '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 21h4"/>',
    "takip": '<circle cx="9.5" cy="8" r="3.8"/><path d="M2.5 20.2c.7-3.7 3.6-5.9 7-5.9s6.3 2.2 7 5.9"/><path d="M19 7.5v6M16 10.5h6"/>',
}
EYLEM = [("kalp", "BEĞEN"), ("yorum", "YORUM YAP"), ("kaydet", "KAYDET"), ("paylas", "PAYLAŞ"), ("zil", "BİLDİRİMLERİ AÇ")]
SON_SLOGAN = {"bulten": "Spor gündeminin akşam özeti.", "ekran": "Rakamların arkasındaki hikâye.",
              "perde": "Büyük anların bilinmeyen hikâyeleri."}


def _ik(ad, w, col, sw=1.6):
    return (f'<svg viewBox="0 0 24 24" style="width:{w}px;height:{w}px;flex:none;fill:none;stroke:{col};stroke-width:{sw};'
            f'stroke-linecap:round;stroke-linejoin:round">{_IK[ad]}</svg>')


def _rozet(tx, br, bg, ray="rgba(255,255,255,.18)"):
    """Beş eylem tek satırda, eşit sütunlarda (simetrik): daire içinde ikon, altında etiket; daireler ince bir rayla bağlı."""
    r = '<div class=ray></div>' + "".join(f'<div class=rz><i>{_ik(ik, 62, GREEN, 1.6)}</i><b>{ad}</b></div>' for ik, ad in EYLEM)
    css = (f".rzs{{left:64px;right:64px;display:grid;grid-template-columns:repeat(5,1fr);gap:12px}}"
           f".ray{{position:absolute;left:9%;right:9%;top:78px;height:2px;background:linear-gradient(90deg,transparent,{ray} 12%,{ray} 88%,transparent)}}"
           f".rz{{position:relative;display:flex;flex-direction:column;align-items:center;gap:22px;color:{tx}}}"
           f".rz i{{width:156px;height:156px;border-radius:50%;border:2px solid {br};background:{bg};display:flex;align-items:center;justify-content:center}}"
           f".rz b{{font-weight:800;font-size:20px;letter-spacing:.06em;text-align:center;white-space:nowrap}}")
    return r, css


def _via(col, kose=""):
    return (f'<div class=ft style="color:{col}"><span style="font-weight:800;letter-spacing:.2em;opacity:.8">FORKAS ARENA · {kose}</span>'
            f'<span style="font-weight:700;opacity:.85">via @forkasapp</span></div>')


def son(p, i, n):
    k = p.get("kose", "bulten"); sl = p.get("slogan") or SON_SLOGAN[k]
    # ORTAK TİPOGRAFİ (Buğra, 15 Ara): üç köşede aynı font, boyut ve konum
    TT = "top:230px;font-family:Anton;font-size:230px;line-height:.86;white-space:nowrap"
    HN = "top:480px;font-family:Anton;font-size:84px;line-height:1;white-space:nowrap"
    DS = "top:592px;font-family:Inter,sans-serif;font-size:34px;font-weight:600;line-height:1.3"
    if k == "bulten":
        rz, rcss = _rozet("#fff", "rgba(255,255,255,.3)", "#0b1838")
        css = rcss + f"""
.bg{{inset:0;background:url({T['stad2']}) center/cover}}.tn{{inset:0;background:linear-gradient(180deg,rgba(6,14,40,.72),rgba(6,14,40,.9) 55%,rgba(4,10,30,.97))}}
.ln{{left:64px;top:206px;width:80px;height:6px;background:{GREEN}}}
.tt{{left:56px;{TT};color:#fff}}
.hn{{left:64px;{HN};color:{GREEN}}}
.ds{{left:64px;{DS};color:rgba(255,255,255,.85)}}
.mk{{right:64px;top:468px;width:200px;height:200px;border-radius:50%;box-shadow:0 0 0 8px rgba(34,198,107,.9),0 0 80px rgba(34,198,107,.35)}}
.hr{{left:64px;right:64px;top:850px;height:1px;background:rgba(255,255,255,.18)}}
.rzs{{top:930px}}
"""
        body = f"""<div class="a bg"></div><div class="a tn"></div>{hd("BÜLTEN", GREEN, "#fff")}
<img class="a mk" src="{LOGO}"><div class="a tt">TAKİP ET</div><div class="a hn">@FORKASARENA</div><div class="a ds">{sl}</div>
<div class="a hr"></div><div class="a rzs">{rz}</div>{_via("#fff", "BÜLTEN")}"""
        return page(body, css, "#081a44", ("1", ".06"))
    if k == "ekran":
        rz, rcss = _rozet(INK, "rgba(10,20,48,.18)", "#fff", "rgba(10,20,48,.2)")
        css = rcss + f"""
.blk{{left:0;top:0;width:1080px;height:800px;background:{NAVY};clip-path:polygon(0 0,100% 0,100% 88%,0 100%)}}
.blk2{{left:0;top:0;width:1080px;height:800px;background:url({T['stad2']}) center/cover;opacity:.18;mix-blend-mode:luminosity;clip-path:polygon(0 0,100% 0,100% 88%,0 100%)}}
.tt{{left:56px;{TT};color:#fff}}
.tt em{{font-style:normal;color:{GREEN}}}
.hn{{left:64px;{HN};color:{GREEN}}}
.ds{{left:64px;{DS};color:rgba(255,255,255,.85)}}
.mk{{right:70px;top:520px;width:250px;height:250px;border-radius:50%;box-shadow:0 0 0 10px #f3f1ea,0 24px 50px rgba(10,20,48,.35)}}
.ic{{right:84px;top:240px}}
.rzs{{top:930px;right:64px}}
"""
        body = f"""<div class="a blk"></div><div class="a blk2"></div>{hd("DEV EKRAN", GREEN, "#fff")}
<div class="a tt">TAKİP ET</div>
<div class="a hn">@FORKASARENA</div><div class="a ds">{sl}</div><img class="a mk" src="{LOGO}">
<div class="a rzs">{rz}</div>{_via(INK, "DEV EKRAN")}"""
        return page(body, css, "#f3f1ea", ("0", ".07"))
    rz, rcss = _rozet(CREAM, "rgba(244,235,214,.4)", "#0c3a24", "rgba(244,235,214,.25)")
    css = rcss + f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}.tn{{inset:0;background:radial-gradient(ellipse at 30% 30%,rgba(3,24,14,.25),rgba(3,24,14,.7))}}
.mk{{left:64px;top:470px;width:200px;height:200px;border-radius:50%;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.tt{{left:56px;{TT};color:{CREAM}}}
.hn{{left:300px;{HN};color:{GREEN}}}
.ds{{left:300px;right:64px;{DS};color:{CREAM};opacity:.9}}
.hr{{left:64px;right:64px;top:850px;height:0;border-top:2px dashed rgba(244,235,214,.35)}}
.rzs{{top:930px}}
"""
    body = f"""<div class="a bg"></div><div class="a tn"></div>{hd("PERDE ARKASI", GREEN, CREAM)}
<img class="a mk" src="{LOGO}"><div class="a tt">TAKİP ET</div><div class="a hn">@FORKASARENA</div>
<div class="a ds">{sl}</div><div class="a hr"></div><div class="a rzs">{rz}</div>{_via(CREAM, "PERDE ARKASI")}"""
    return page(body, css, "#0a3a22", ("1", ".07"))

PAGES = [("01-bulten-kapak", bulten_kapak), ("02-bulten-dun-gece", bulten_dun), ("03-bulten-bugun", bulten_bugun),
         ("04-dev-ekran", dev_ekran), ("05-perde-kapak", perde_kapak), ("06-perde-ic", perde_ic)]

SAMPLE_KAPAK = {"tag": "Süper Lig", "comps": ["super-lig"], "kicker": "13 ARALIK 2026 · PAZAR", "title": "DÜN GECE SÜPER LİG",
                "home": "Eyüpspor", "away": "Galatasaray", "score": "0-4", "goals": ["Batrakov 17'", "Eren 32'", "Sara 34'", "Nhaga 83'"],
                "ticker": {"time": "19.00", "label": "BU AKŞAM · KADIKÖY", "text": "Bu akşam 19.00'da Kadıköy'de derbi var.", "crests": ["Fenerbahçe", "Trabzonspor"]},
                "source": "Hürriyet, Fanatik, HT Spor"}

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "--spec":
    render_spec(sys.argv[2], sys.argv[3]); sys.exit(0)

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / "posts" / "onizleme-v4"); out.mkdir(parents=True, exist_ok=True)
    only = sys.argv[2:] or None
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, fn in PAGES:
            if only and not any(o in name for o in only): continue
            pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(fn(SAMPLE_KAPAK) if fn is bulten_kapak else fn()); pg.wait_for_timeout(300)
            pg.evaluate(FIT_JS)
            for w in pg.evaluate(CHECK_JS): print(f"UYARI {name}: {w}")
            pg.screenshot(path=str(out / f"{name}.jpg"), type="jpeg", quality=92); pg.close(); print(out / f"{name}.jpg")
        b.close()
