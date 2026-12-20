"""Reklam tanıtım hikâyesi (tek seferlik, Buğra 20 Ara — v2 geri bildirimi). Tarihsiz; mevcut v4 hikâye iskeleti.
Kullanım: python3 posts/reklam/tanitim-1/render.py"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "pipeline" / "v4"))
import hikaye as Hk, tasarim as V
from tasarim import GREEN, NAVY2, T
from playwright.sync_api import sync_playwright

P = lambda x: V.uri(R / "posts" / x)
POST = [("2026-12-20/perde-arkasi/01-kapak.jpg", "10.00", "PERDE ARKASI"),
        ("2026-12-19/dev-ekran/01-ekran.jpg", "14.00", "DEV EKRAN"),
        ("reklam/tanitim-1/ornek/bulten-kapak.jpg", "19.00", "ARENA BÜLTEN")]
HIK = [(["reklam/tanitim-1/ornek/gunun-maclari.jpg", "reklam/tanitim-1/ornek/gunun-sonuclari.jpg"], "GÜNÜN MAÇLARI VE SONUÇLARI", "saatler, kanallar, skorlar"),
       (["2026-12-19/gundem-2307/01-liverpool-tottenham.jpg"], "ANLIK PAYLAŞIMLAR", "maç biter bitmez skor"),
       (["reklam/tanitim-1/ornek/son-dakika-lopes.jpg"], "SON DAKİKA", "haberler ve gelişmeler")]

s = {"kose": "SPOR MEDYASI", "kicker": "TÜM BRANŞLARDA MAÇ SONUÇLARI, HABERLER VE HİKÂYELER"}
posts = "".join(f'<div class=c><div class=im><img src="{P(f)}"></div><b>{t}</b><small>{a}</small></div>' for f, t, a in POST)
hiks = "".join(f'<div class=c><div class="st n{len(fs)}">' + "".join(f'<div class=im><img src="{P(f)}"></div>' for f in fs) + f'</div><b class=s>{a}</b><small>{d}</small></div>' for fs, a, d in HIK)
ey = "".join(f'<span><i>{V._ik(ik, 30, GREEN, 1.8)}</i>{ad}</span>' for ik, ad in V.EYLEM if ik != "zil")
css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ttl{{left:64px;top:252px;font-size:130px;line-height:.92;white-space:nowrap;color:#fff;white-space:normal}}.ttl em{{color:{GREEN};font-style:normal}}
.alt{{left:64px;top:400px;color:rgba(255,255,255,.9);font-size:38px;font-weight:600;white-space:nowrap}}
.sb{{left:64px;right:64px;display:flex;align-items:center;gap:18px;color:rgba(255,255,255,.9);font-weight:900;font-size:26px;letter-spacing:.2em;white-space:nowrap}}
.sb:after{{content:"";flex:1;height:2px;background:rgba(255,255,255,.2)}}
.g{{left:64px;right:64px;display:grid;grid-template-columns:repeat(3,350px);justify-content:center;gap:58px}}.g2{{grid-template-columns:556px 270px 270px;gap:36px}}.g2 .c b.s{{white-space:nowrap;font-size:30px}}.st{{display:flex;gap:16px;width:100%;justify-content:center}}.st .im{{width:270px;flex:none}}
.c{{display:flex;flex-direction:column;align-items:center;color:#fff;text-align:center}}
.im{{width:100%;border-radius:12px;overflow:hidden;box-shadow:0 22px 44px rgba(0,0,0,.5),0 0 0 3px rgba(255,255,255,.85)}}.im img{{display:block;width:100%}}
.c b{{margin-top:16px;font-family:Anton;font-size:46px;color:{GREEN};line-height:1}}.c b.s{{font-size:32px;color:#fff}}
.c small{{margin-top:6px;font-size:22px;font-weight:800;letter-spacing:.12em;opacity:.85}}.g2 .c small{{font-weight:600;letter-spacing:.02em;font-size:22px;white-space:nowrap}}
.kick{{font-size:21px!important;letter-spacing:.1em!important}}
.ey{{left:64px;right:64px;top:1864px;display:flex;justify-content:center;gap:34px;color:rgba(255,255,255,.85);font-size:21px;font-weight:800;letter-spacing:.06em}}
.tk{{left:0;right:0;top:1762px;display:flex;justify-content:center}}.tk span{{display:flex;align-items:center;gap:16px;padding:16px 40px;border:3px solid {GREEN};border-radius:999px;background:rgba(34,198,107,.14);color:#fff;font-size:32px;font-weight:900;letter-spacing:.14em;box-shadow:0 0 40px rgba(34,198,107,.25)}}.tk b{{color:{GREEN}}}
.ey span{{display:flex;align-items:center;gap:10px}}.ey i{{display:flex}}
"""
body = (f'<div class="a bg"></div>{Hk.FRONT}{Hk.head(s)}{Hk.kick(s)}'
        f'<div class="a ttl">SPORUN <em>MERKEZİ</em></div>'
        f'<div class="a sb" style="top:430px">GÖNDERİLER</div><div class="a g" style="top:484px">{posts}</div>'
        f'<div class="a sb" style="top:1062px">HİKÂYELER</div><div class="a g g2" style="top:1116px">{hiks}</div>'
        f'<div class="a ey">{ey}</div><div class="a tk"><span>TAKİP ET <b>@FORKASARENA</b></span></div>')
html = Hk.page(body, css, "#081a44")
out = pathlib.Path(__file__).parent / "01-tanitim.jpg"
if __name__ == "__main__":
  with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": Hk.W, "height": Hk.H}); pg.set_content(html); pg.wait_for_timeout(400)
    pg.screenshot(path=str(out), type="jpeg", quality=92); b.close()
  print(out)
