"""Forkas Arena v3 örnekleri — docs/marka-sistemi.md'ye göre, her sayfa bağımsız art direction."""
import base64, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "pipeline"))
import render as RN
from playwright.sync_api import sync_playwright

NAVY, GREEN, WHITE, CREAM, DARK = "#173B82", "#22C66B", "#FFFFFF", "#F4EBD6", "#101B2B"
LOGO = "data:image/svg+xml;base64," + base64.b64encode((R / "brand/logo.svg").read_bytes()).decode()
L = lambda t: RN.logo_uri(t)
COMP = lambda f, h: f'<img src="data:image/svg+xml;base64,{base64.b64encode((R/"brand/logos/comp"/f).read_bytes()).decode()}" style="height:{h}px;width:auto">'
GRAIN = ('<svg style="position:absolute;inset:0;pointer-events:none" width="1080" height="1350"><filter id="g">'
         '<feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="4"/>'
         '<feColorMatrix values="0 0 0 0 {c} 0 0 0 0 {c} 0 0 0 0 {c} 0 0 0 {o} 0"/></filter>'
         '<rect width="1080" height="1350" filter="url(#g)"></rect></svg>')

def page(bg, fg, body, grain=("1", ".04")):
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{bg};color:{fg};font-family:Inter,sans-serif}}
.a{{position:absolute}}.B{{font-family:'Bebas Neue'}}.A{{font-family:Anton}}.O{{font-family:Oswald}}
.brand{{display:flex;align-items:center;gap:12px;font-weight:700;font-size:18px;letter-spacing:.16em}}
.brand img{{width:40px;height:40px;border-radius:50%}}
</style></head><body>{body}{GRAIN.format(c=grain[0], o=grain[1])}</body></html>"""

def brand(x, y, col, op=1):
    return f'<div class="a brand" style="left:{x}px;top:{y}px;color:{col};opacity:{op}"><img src="{LOGO}">FORKAS ARENA</div>'

def foot(src, pg, col, op=.6):
    return (f'<div class=a style="left:64px;bottom:52px;font-size:18px;font-weight:500;color:{col};opacity:{op}">Kaynak: {src}</div>'
            f'<div class=a style="right:64px;bottom:52px;font-size:18px;font-weight:700;letter-spacing:.12em;color:{col};opacity:{op}">{pg}</div>')

def crest(team, s, bg=None):
    sty = f"background:{bg};border-radius:50%;padding:{int(s*.14)}px;" if bg else ""
    return f'<img src="{L(team)}" style="width:{s}px;height:{s}px;object-fit:contain;{sty}flex:none">'

# 1 — ARENA BÜLTEN kapak: "Manşet" — koyu zemin, ekranı dolduran skor, yeşil "bugün" şeridi
p1 = page(DARK, WHITE, f"""
{brand(64, 60, WHITE, .75)}
<div class="a" style="right:64px;top:66px;font-size:20px;font-weight:600;color:rgba(255,255,255,.6)">13 Aralık 2026 · Pazar</div>
<div class="a B" style="left:64px;top:150px;font-size:64px;line-height:1;color:{GREEN};letter-spacing:.02em">ARENA BÜLTEN</div>
<div class="a" style="left:64px;right:64px;top:260px;display:flex;justify-content:space-between;align-items:center">
  <div style="display:flex;align-items:center;gap:22px">{crest("Eyüpspor", 92, WHITE)}<span class=B style="font-size:84px;line-height:1">EYÜPSPOR</span></div>
  <div style="display:flex;align-items:center;gap:22px"><span class=B style="font-size:84px;line-height:1">GALATASARAY</span>{crest("Galatasaray", 92, WHITE)}</div>
</div>
<div class="a A" style="left:0;right:0;top:372px;text-align:center;font-size:560px;line-height:.86;letter-spacing:-.01em">0<span style="color:{GREEN};margin:0 .06em">–</span>4</div>
<div class="a" style="left:64px;right:64px;top:892px;display:flex;justify-content:flex-end;gap:34px;font-size:30px;font-weight:600">
  <span>Batrakov <b style="color:{GREEN}">17’</b></span><span>Eren <b style="color:{GREEN}">32’</b></span><span>Sara <b style="color:{GREEN}">34’</b></span><span>Nhaga <b style="color:{GREEN}">83’</b></span></div>
<div class="a" style="left:0;right:0;top:1040px;height:200px;background:{GREEN};color:{DARK}">
  <div class="a B" style="left:64px;top:30px;font-size:40px;letter-spacing:.06em">BUGÜN</div>
  <div class="a A" style="left:64px;top:74px;font-size:96px;line-height:1">19.00</div>
  <div class="a" style="left:300px;top:84px;display:flex;align-items:center;gap:16px;white-space:nowrap">{crest("Fenerbahçe", 66, WHITE)}<span class=B style="font-size:64px;line-height:1">FENERBAHÇE – TRABZONSPOR</span>{crest("Trabzonspor", 66, WHITE)}</div>
</div>
{foot("Hürriyet, Fanatik, HT Spor", "1/3", WHITE)}""", ("1", ".035"))

# 2 — DÜN GECE: "Sonuç sayfası" — beyaz, gazete disiplini, skor sütunu
def rows(items):
    out = ""
    for h, s, a in items:
        hs, as_ = s.split("-")
        out += f"""<div style="display:flex;align-items:center;height:132px;border-bottom:2px solid rgba(23,59,130,.12)">
<div style="flex:1;display:flex;justify-content:flex-end;align-items:center;gap:18px"><span class=O style="font-weight:600;font-size:42px;text-transform:uppercase;text-align:right;line-height:1">{h}</span>{crest(h, 62)}</div>
<div class=A style="width:210px;text-align:center;font-size:86px;color:{NAVY}">{hs}<span style="color:{GREEN};margin:0 12px">-</span>{as_}</div>
<div style="flex:1;display:flex;align-items:center;gap:18px">{crest(a, 62)}<span class=O style="font-weight:600;font-size:42px;text-transform:uppercase;line-height:1">{a}</span></div></div>"""
    return out
p2 = page(WHITE, NAVY, f"""
{brand(64, 60, NAVY)}
<div class="a" style="right:64px;top:66px;font-size:20px;font-weight:700;letter-spacing:.12em">ARENA BÜLTEN</div>
<div class="a A" style="left:60px;top:132px;font-size:200px;line-height:1;color:{DARK}">DÜN GECE</div>
<div class="a" style="left:64px;top:356px;font-size:24px;font-weight:600;color:rgba(23,59,130,.6)">12 Aralık 2026, Cumartesi</div>
<div class="a" style="left:64px;right:64px;top:430px">
 <div style="display:flex;align-items:center;gap:16px;padding-bottom:10px;border-bottom:6px solid {NAVY}">{COMP("super-lig.svg",44)}<span class=B style="font-size:40px;letter-spacing:.04em">SÜPER LİG</span></div>
 {rows([("Alanyaspor","1-2","Samsunspor"),("Erzurumspor","0-1","Kasımpaşa")])}
 <div style="height:44px"></div>
 <div style="display:flex;align-items:center;gap:16px;padding-bottom:10px;border-bottom:6px solid {NAVY}">{COMP("premier-league.svg",44)}<span class=B style="font-size:40px;letter-spacing:.04em">PREMİER LİG</span></div>
 {rows([("Manchester City","3-3","Chelsea"),("Liverpool","0-0","Leeds United")])}
</div>
{foot("Hürriyet, Fanatik, ESPN, NBC Sports", "2/3", NAVY)}""", ("0", ".025"))

# 3 — BUGÜN: "Derbi gecesi" — lacivert, saat kahraman, iki arma karşı karşıya
p3 = page(NAVY, WHITE, f"""
{brand(64, 60, WHITE, .75)}
<div class="a B" style="right:64px;top:62px;font-size:40px;letter-spacing:.04em">BUGÜN</div>
<div class="a" style="left:64px;right:64px;top:150px;display:flex;align-items:center;gap:20px;padding:22px 0;border-top:2px solid rgba(255,255,255,.25);border-bottom:2px solid rgba(255,255,255,.25)">
  <span class=A style="font-size:56px;line-height:1">16.00</span>{crest("Göztepe",52,WHITE)}<span class=B style="font-size:50px;line-height:1">GÖZTEPE – KONYASPOR</span>{crest("Konyaspor",52,WHITE)}
  <span style="margin-left:auto;font-size:20px;font-weight:600;color:rgba(255,255,255,.65)">beIN SPORTS MAX 1</span></div>
<div class="a" style="left:64px;top:326px;display:flex;align-items:center;gap:14px"><span style="background:{WHITE};border-radius:8px;padding:6px 8px;display:flex">{COMP("super-lig.svg",40)}</span><span class=B style="font-size:44px;color:{GREEN};letter-spacing:.04em">SÜPER LİG · DERBİ</span></div>
<div class="a A" style="left:52px;top:376px;font-size:330px;line-height:1;color:{GREEN}">19.00</div>
<div class="a" style="left:64px;right:64px;top:760px;display:flex;justify-content:space-between;align-items:flex-start">
  <div style="width:420px">{crest("Fenerbahçe",176,WHITE)}<div class=B style="font-size:96px;line-height:1;margin-top:26px">FENERBAHÇE</div></div>
  <div class=A style="font-size:84px;line-height:1;margin-top:46px;color:rgba(255,255,255,.35)">VS</div>
  <div style="width:420px;text-align:right">{crest("Trabzonspor",176,WHITE)}<div class=B style="font-size:96px;line-height:1;margin-top:26px">TRABZONSPOR</div></div>
</div>
<div class="a" style="left:64px;top:1170px;font-size:26px;font-weight:700">beIN SPORTS 1</div>
{foot("TFF, beIN SPORTS", "3/3", WHITE)}""", ("1", ".035"))

# 4 — DEV EKRAN: "Tek rakam" — beyaz, rakam kadrajı doldurur, veri çizgisi anlamı taşır
X = lambda m: 64 + 952 * m / 90
ticks = "".join(f'<div class=a style="left:{X(m):.0f}px;top:{1150 if m % 45 else 1140}px;width:2px;height:{14 if m % 45 else 34}px;background:{NAVY}"></div>' for m in range(0, 91, 15))
p4 = page(WHITE, NAVY, f"""
{brand(64, 60, NAVY)}
<div class="a" style="right:64px;top:62px;text-align:right"><div class=B style="font-size:40px;line-height:1">DEV EKRAN</div><div style="font-size:16px;font-weight:700;letter-spacing:.14em;opacity:.55;margin-top:4px">GÜNÜN RAKAMI · NO. 001</div></div>
<div class="a A" style="left:58px;top:110px;font-size:860px;line-height:1;letter-spacing:-.04em;color:{NAVY}">17</div>
<div class="a B" style="left:676px;top:480px;font-size:108px;line-height:.9;color:{DARK}">DAKİKADA<br><span style="color:{GREEN}">3 GOL</span></div>
<div class="a" style="left:64px;top:1010px;width:700px;font-size:38px;font-weight:600;line-height:1.3;color:{DARK}">Galatasaray’ın ilk üç golü 17. ile 34. dakika arasında geldi.</div>
<div class="a" style="right:64px;top:1018px;display:flex;align-items:center;gap:12px;font-size:18px;font-weight:700;letter-spacing:.1em">{crest("Galatasaray",46)}SÜPER LİG · 15. HAFTA</div>
<div class=a style="left:64px;right:64px;top:1156px;height:4px;background:rgba(23,59,130,.18)"></div>
<div class=a style="left:{X(17):.0f}px;width:{X(34)-X(17):.0f}px;top:1150px;height:16px;background:{GREEN}"></div>
{ticks}
<div class=a style="left:{X(17)-30:.0f}px;top:1182px;width:60px;text-align:center;font-weight:800;font-size:20px">17’</div>
<div class=a style="left:{X(34)-30:.0f}px;top:1182px;width:60px;text-align:center;font-weight:800;font-size:20px">34’</div>
<div class=a style="left:{X(90)-40:.0f}px;top:1182px;width:60px;text-align:center;font-weight:600;font-size:18px;opacity:.5">90’</div>
{foot("Hürriyet, haber.com", "", NAVY)}""", ("0", ".02"))

# 5 — PERDE ARKASI kapak: "Arşiv dergisi" — krem, yıl kahraman, sakin tipografi
p5 = page(CREAM, DARK, f"""
{brand(64, 60, NAVY)}
<div class="a" style="right:64px;top:66px;font-size:18px;font-weight:700;letter-spacing:.16em;color:{NAVY}">BİLİYOR MUYDUN?</div>
<div class="a B" style="left:64px;top:170px;font-size:56px;letter-spacing:.04em;color:{NAVY}">PERDE ARKASI</div>
<div class=a style="left:64px;top:240px;width:120px;height:6px;background:{GREEN}"></div>
<div class="a A" style="left:40px;top:270px;font-size:500px;line-height:1;letter-spacing:-.02em;color:{NAVY}">2000</div>
<div class="a" style="left:64px;top:860px;width:760px;font-size:52px;font-weight:800;line-height:1.18;letter-spacing:-.015em;color:{DARK}">Galatasaray, UEFA Kupası’nı kazanan ilk Türk takımı oldu.</div>
<div class="a" style="right:64px;top:866px">{crest("Galatasaray",120)}</div>
<div class="a" style="left:64px;right:64px;top:1112px;border-top:2px solid {DARK};padding-top:20px;display:flex;justify-content:space-between">
  <span class=B style="font-size:44px;letter-spacing:.06em">17 MAYIS 2000 — KOPENHAG</span><span class=B style="font-size:44px;color:{NAVY}">1/2 →</span></div>
""", ("0", ".07"))

# 6 — KOPENHAG GECESİ: "Hikâye akışı" — krem, iki dev sayı + iki satır, ritim değişir
p6 = page(CREAM, DARK, f"""
{brand(64, 60, NAVY)}
<div class="a B" style="right:64px;top:62px;font-size:40px;color:{NAVY}">PERDE ARKASI</div>
<div class="a A" style="left:62px;top:140px;font-size:150px;line-height:.95;color:{NAVY}">KOPENHAG<br>GECESİ</div>
<div class=a style="left:64px;right:64px;top:470px;height:6px;background:{DARK}"></div>
<div class="a A" style="left:64px;top:500px;font-size:230px;line-height:1;color:{NAVY}">0-0</div>
<div class="a" style="left:64px;top:770px;width:420px;font-size:34px;font-weight:700;line-height:1.25">Arsenal’le 120 dakikada gol çıkmadı.</div>
<div class="a A" style="left:572px;top:500px;font-size:230px;line-height:1;color:{GREEN};-webkit-text-stroke:3px {NAVY}">4-1</div>
<div class="a" style="left:572px;top:770px;width:440px;font-size:34px;font-weight:700;line-height:1.25">Galatasaray kupayı penaltılarla aldı.</div>
<div class=a style="left:540px;top:510px;width:2px;height:350px;background:rgba(16,27,43,.25)"></div>
<div class=a style="left:64px;right:64px;top:900px;height:2px;background:{DARK}"></div>
<div class="a" style="left:64px;right:64px;top:924px;display:flex;align-items:baseline;gap:30px"><span class=B style="font-size:84px;line-height:1;color:{NAVY};width:300px">UZATMA</span><span style="font-size:34px;font-weight:700">Hagi uzatmada kırmızı kart gördü.</span></div>
<div class=a style="left:64px;right:64px;top:1040px;height:2px;background:rgba(16,27,43,.25)"></div>
<div class="a" style="left:64px;right:64px;top:1064px;display:flex;align-items:baseline;gap:30px"><span class=B style="font-size:84px;line-height:1;color:{NAVY};width:300px">POPESCU</span><span style="font-size:34px;font-weight:700">Son penaltıyı Popescu gole çevirdi.</span></div>
{foot("UEFA arşivi", "2/2", DARK)}""", ("0", ".07"))

out = pathlib.Path(__file__).parent / "out"; out.mkdir(exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for n, doc in [("1-bulten-kapak", p1), ("2-bulten-dun-gece", p2), ("3-bulten-bugun", p3), ("4-dev-ekran", p4), ("5-perde-kapak", p5), ("6-perde-kopenhag", p6)]:
        pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(doc); pg.wait_for_timeout(400)
        over = pg.evaluate("()=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&e.closest('svg')==null&&(r.right>1046.5||r.left<33.5)}).map(e=>(e.className||e.tagName)+':'+(e.textContent||'').slice(0,20)).slice(0,4)")
        if over: print("UYARI", n, over)
        pg.screenshot(path=str(out / f"{n}.jpg"), type="jpeg", quality=93); pg.close()
    b.close()
print("ok")
