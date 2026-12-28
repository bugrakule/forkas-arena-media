"""Reklam tanıtım hikâyesi 2 (Buğra 28 Ara: "reklam verip kullanıcı çekebilelim"). Tek mesaj: kanca soru + gerçek
paylaşım örnekleri (yelpaze) + vaat maddeleri + takip et. Tarihsiz metin; örnekler 28 Ara paylaşımları.
Kullanım: python3 posts/reklam/tanitim-2/render.py"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "pipeline" / "v4"))
import hikaye as Hk, tasarim as V
from tasarim import GREEN, T
from playwright.sync_api import sync_playwright

P = lambda x: V.uri(R / "posts" / x)
FAN = [("2026-12-28/gundem-1107/01-alperen-36.jpg", -9, 70, 40), ("2026-12-28/gundem-1907/01-kadin-kupa-sampiyon.jpg", 0, 365, 0),
       ("2026-12-28/gundem-0107/01-palace-arsenal.jpg", 9, 660, 40)]
VAAT = [("MAÇ BİTER BİTMEZ", "skor, goller, kritik anlar"), ("TRANSFER", "resmi açıklamalar ve güçlü iddialar"),
        ("TÜM BRANŞLAR", "futbol, basketbol, NBA, olimpiyat"), ("DEV RAKAMLAR", "sporun unutulmaz anları")]
s = {"kose": "SPOR MEDYASI", "kicker": "SPOR GÜNDEMİ TEK HESAPTA"}
fan = "".join(f'<div class=f style="left:{x}px;top:{620 + y}px;transform:rotate({r}deg);z-index:{5 if r == 0 else 3}"><img src="{P(f)}"></div>' for f, r, x, y in FAN)
vaat = "".join(f'<div class=v><i></i><div><b>{t}</b><small>{d}</small></div></div>' for t, d in VAAT)
css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.glow{{left:140px;top:620px;width:800px;height:700px;background:radial-gradient(closest-side,rgba(34,198,107,.32),transparent);filter:blur(10px)}}
.ttl{{left:64px;top:262px;font-size:150px;line-height:.9;color:#fff;white-space:normal}}.ttl em{{color:{GREEN};font-style:normal}}
.f{{position:absolute;width:350px;border-radius:16px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.6),0 0 0 4px rgba(255,255,255,.9)}}.f img{{display:block;width:100%}}
.vs{{left:64px;right:64px;top:1330px;display:grid;grid-template-columns:1fr 1fr;gap:22px 40px}}
.v{{display:flex;gap:18px;align-items:flex-start;color:#fff}}.v i{{flex:none;width:14px;height:14px;margin-top:12px;background:{GREEN};transform:rotate(45deg)}}
.v b{{display:block;font-family:Anton;font-size:46px;line-height:1.05;white-space:nowrap}}.v small{{display:block;font-size:25px;font-weight:600;opacity:.85;margin-top:4px}}
.tk{{left:0;right:0;top:1660px;display:flex;justify-content:center}}.tk span{{display:flex;align-items:center;gap:16px;padding:20px 48px;border-radius:999px;background:{GREEN};color:#06142e;font-size:38px;font-weight:900;letter-spacing:.12em;box-shadow:0 0 60px rgba(34,198,107,.45)}}
.ey{{left:64px;right:64px;top:1772px;text-align:center;color:rgba(255,255,255,.85);font-size:26px;font-weight:700}}
"""
body = (f'<div class="a bg"></div>{Hk.FRONT}{Hk.head(s)}{Hk.kick(s)}'
        f'<div class="a ttl">SPORDA HİÇBİR<br>ŞEYİ <em>KAÇIRMA</em></div><div class="a glow"></div>{fan}'
        f'<div class="a vs">{vaat}</div><div class="a tk"><span>TAKİP ET · @FORKASARENA</span></div>'
        f'<div class="a ey">Her gün maç saatleri, sonuçlar ve akşam bülteni</div>')
html = Hk.page(body, css, "#081a44")
out = pathlib.Path(__file__).parent / "01-tanitim.jpg"
if __name__ == "__main__":
  with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": Hk.W, "height": Hk.H}); pg.set_content(html); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out), type="jpeg", quality=92); b.close()
  print(out)
