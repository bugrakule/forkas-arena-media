"""Reklam tanıtım hikâyesi (tek seferlik, Buğra 20 Ara). Tarihsiz/evrensel; mevcut v4 hikâye iskeletini kullanır.
Kullanım: python3 posts/reklam/tanitim-1/render.py"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "pipeline" / "v4"))
import hikaye as Hk, tasarim as V
from tasarim import GREEN, NAVY2, CREAM, T
from playwright.sync_api import sync_playwright

ON = [R / "posts/2026-12-20/perde-arkasi/01-kapak.jpg", R / "posts/2026-12-19/arena-bulten/01-kapak.jpg", R / "posts/2026-12-19/dev-ekran/01-ekran.jpg"]
SIRA = [("10.00", "PERDE ARKASI", "Büyük anların bilinmeyen hikâyeleri"),
        ("14.00", "DEV EKRAN", "Bir rakamda koca bir başarı"),
        ("19.00", "ARENA BÜLTEN", "Günün spor gündemi tek yerde"),
        ("MAÇ SONU", "ANINDA SONUÇ", "Goller, kartlar ve maçın akışı")]

s = {"kose": "SPOR MEDYASI", "kicker": "TÜRK SPORUNUN GÜNLÜK ÖZETİ"}
kart = "".join(f'<div class="k k{i}"><img src="{V.uri(p)}"></div>' for i, p in enumerate(ON))
sira = "".join(f'<div class=r><span class=t>{t}</span><div><b>{V.TR(a)}</b><small>{b}</small></div></div>' for t, a, b in SIRA)
css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ttl{{left:64px;top:252px;font-size:132px;line-height:.92;color:#fff;white-space:normal}}.ttl em{{color:{GREEN};font-style:normal}}
.yel{{left:0;right:0;top:520px;height:560px}}
.k{{position:absolute;top:0;width:330px;border-radius:14px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 0 4px rgba(255,255,255,.9)}}
.k img{{display:block;width:100%}}
.k0{{left:70px;top:70px;transform:rotate(-7deg)}}.k2{{right:70px;top:70px;transform:rotate(7deg)}}
.k1{{left:50%;margin-left:-180px;width:360px;top:10px;z-index:2}}
.lst{{left:64px;right:64px;top:1100px;display:flex;flex-direction:column;gap:16px}}
.r{{display:grid;grid-template-columns:230px 1fr;align-items:center;background:linear-gradient(90deg,rgba(6,16,44,.88),rgba(18,44,104,.75));border-left:8px solid {GREEN};padding:20px 24px;color:#fff}}
.r .t{{font-family:Anton;font-size:52px;color:{GREEN};white-space:nowrap}}
.r b{{display:block;font-size:36px;font-weight:900;letter-spacing:.04em}}.r small{{display:block;font-size:25px;opacity:.8;margin-top:4px}}
.cta{{left:64px;right:64px;top:1680px;height:120px;background:{GREEN};display:flex;align-items:center;justify-content:center;gap:26px;color:{NAVY2};
 font-family:Anton;font-size:64px;letter-spacing:.02em;clip-path:polygon(0 0,100% 0,98% 100%,0 100%)}}
.cta span{{font-family:Inter;font-weight:900;font-size:38px;letter-spacing:.06em}}
"""
body = (f'<div class="a bg"></div>{Hk.FRONT}{Hk.head(s)}{Hk.kick(s)}'
        f'<div class="a ttl">SPORU HER GÜN<br><em>BİR BAKIŞTA</em></div><div class="a yel">{kart}</div>'
        f'<div class="a lst">{sira}</div><div class="a cta">TAKİP ET <span>→ @FORKASARENA</span></div>')
html = Hk.page(body, css, "#081a44")
out = pathlib.Path(__file__).parent / "01-tanitim.jpg"
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": Hk.W, "height": Hk.H}); pg.set_content(html); pg.wait_for_timeout(400)
    pg.screenshot(path=str(out), type="jpeg", quality=92); b.close()
print(out)
