"""@forkasarena "YAYINDAYIZ!" tanıtım carousel'i (5 × 1080×1350) — @forkasapp'te paylaşılmak üzere. v4 sanat yönetimi.
Kullanım: python3 pipeline/v4/tanitim.py çıktı/"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tasarim as V
from tasarim import T, INK, GREEN, CREAM, uri, page, COMP
from playwright.sync_api import sync_playwright

R = V.R
BL = "#1E3A8A"; NAVY_D = "#0B1F4D"
IMG = lambda p: uri(R / p)
LOGO = V.LOGO

CSS = """
.hd2{position:absolute;left:64px;right:64px;top:56px;display:flex;align-items:center;gap:16px;z-index:40;color:#fff}
.hd2 img{width:60px;height:60px;border-radius:50%}
.hd2 .bb{display:flex;flex-direction:column;line-height:1.02;font-weight:800;font-size:25px;letter-spacing:.15em}
.hd2 .bb small{font-size:19px;letter-spacing:.26em;margin-top:6px;color:#22C66B}
.hd2 .pg{margin-left:auto;font-family:'IBM Plex Mono';font-size:20px;font-weight:600;opacity:.8}
.foot{position:absolute;left:64px;right:64px;top:1262px;height:44px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid currentColor;
 padding-top:14px;font-size:17px;font-weight:700;letter-spacing:.18em;z-index:40}
.kk{font-weight:800;font-size:22px;letter-spacing:.24em;color:#22C66B}
.A{font-family:Anton,Impact,sans-serif}.nw{white-space:nowrap}
"""


def hd(i, col="#fff"):
    return (f'<div class=hd2 style="color:{col}"><img src="{LOGO}"><div class=bb>FORKAS ARENA<small>YAYINDA</small></div>'
            f'<span class=pg>{i:02d} / 05</span></div>')


def foot(col="#fff", right="KAYDIR →"):
    return f'<div class=foot style="color:{col}"><span><b>@FORKASARENA</b> · BİR FORKAS.APP KURULUŞU</span><span>{right}</span></div>'


# 1 — KAPAK: gece stadyumu, dev "YAYINDAYIZ!", logo amblemi, handle
def p1():
    css = CSS + f"""
.bg{{inset:0;background:url({T['stad']}) center/cover}}
.sh{{inset:0;background:linear-gradient(180deg,rgba(5,12,34,.3) 0,rgba(5,12,34,0) 25%,rgba(5,12,34,.35) 50%,rgba(5,12,34,.95) 78%)}}
.emb{{left:50%;top:210px;width:300px;height:300px;margin-left:-150px;border-radius:50%;box-shadow:0 0 0 14px rgba(34,198,107,.18),0 0 120px rgba(34,198,107,.45),0 30px 60px rgba(0,0,0,.55)}}
.big{{left:0;right:0;top:580px;text-align:center;font-size:190px;line-height:1;letter-spacing:.005em;
 background:linear-gradient(176deg,#fff 0,#e9eef8 40%,#9fb0cf 54%,#fff 66%,#c9d3e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 18px 30px rgba(0,0,0,.6))}}
.big em{{font-style:normal;background:linear-gradient(176deg,#7dffb4,{GREEN} 55%,#0f8a47);-webkit-background-clip:text;color:transparent}}
.sub{{left:0;right:0;top:800px;text-align:center;color:#fff;font-size:40px;font-weight:700;line-height:1.3}}
.handle{{left:50%;top:950px;transform:translateX(-50%);background:{GREEN};color:{INK};font-weight:800;font-size:44px;letter-spacing:.04em;padding:18px 38px;
 clip-path:polygon(3% 0,100% 0,97% 100%,0 100%)}}
.live{{left:50%;top:1080px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;color:#fff;font-weight:800;font-size:22px;letter-spacing:.26em}}
.live i{{width:16px;height:16px;border-radius:50%;background:#E5203A;box-shadow:0 0 0 6px rgba(229,32,58,.25)}}
"""
    body = f"""<div class="a bg"></div><div class="a sh"></div>{hd(1)}
<img class="a emb" src="{LOGO}">
<div class="a big A nw">YAYINDAYIZ<em>!</em></div>
<div class="a sub">Türkiye'nin ve dünyanın sporu,<br>her gün tek bir hesapta.</div>
<div class="a handle nw">@forkasarena</div>
<div class="a live nw"><i></i>INSTAGRAM'DA ŞİMDİ YAYINDA</div>
{foot()}"""
    return page(body, css, "#050c22", ("1", ".06"))


# 2 — HER GÜN 3 KÖŞE: gerçek kapak tasarımları kart olarak + saatler
def p2():
    cards = [("10.00", "BÜLTEN", "Dün gece ne oldu, bugün kim oynuyor?", "posts/onizleme-kapak/1a-bulten-futbol.jpg", -4),
             ("13.00", "DEV EKRAN", "Günün rakamı: tek istatistik, tüm hikâye.", "posts/onizleme-kapak/2a-ekran-dakika.jpg", 0),
             ("19.00", "PERDE ARKASI", "Spor tarihinden biliyor muydun?", "posts/onizleme-kapak/3a-perde-kupa.jpg", 4)]
    css = CSS + f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ttl{{left:64px;top:170px;font-size:110px;line-height:1;color:#fff}}
.kk2{{left:64px;top:300px}}
.cards{{left:30px;right:30px;top:400px;display:flex;justify-content:space-between}}
.c{{width:330px;display:flex;flex-direction:column;align-items:center;gap:18px}}
.c img{{width:330px;height:412px;object-fit:cover;box-shadow:0 26px 50px rgba(0,0,0,.55);border:4px solid #fff}}
.t{{font-size:76px;line-height:1;color:{GREEN}}}
.n{{color:#fff;font-weight:800;font-size:28px;letter-spacing:.18em}}
.d{{color:rgba(255,255,255,.9);font-size:27px;font-weight:600;text-align:center;line-height:1.3;padding:0 6px}}
"""
    cs = "".join(f'<div class=c style="transform:rotate({r}deg) translateY({abs(r) * 6}px)"><img src="{IMG(p)}"><span class="t A nw">{t}</span>'
                 f'<span class="n nw">{n}</span><span class=d>{d}</span></div>' for t, n, d, p, r in cards)
    body = f"""<div class="a bg"></div>{hd(2)}
<div class="a ttl A nw">HER GÜN 3 KÖŞE</div><div class="a kk kk2 nw">SABİT SAATLER · ŞIK TASARIMLAR</div>
<div class="a cards">{cs}</div>{foot()}"""
    return page(body, css, "#081a44", ("1", ".05"))


# 3 — GÜN BOYU STORY: telefon çerçevelerinde gerçek story tasarımları
def p3():
    phones = ["posts/2026-12-13/gundem-1700/01-flas-lopes.jpg", "posts/2026-12-13/gundem-1735/01-derbi.jpg", "posts/onizleme-v4/hikaye/05-arsiv.jpg"]
    css = CSS + f"""
.bg{{inset:0;background:url({T['stad2']}) center/cover}}
.sh{{inset:0;background:linear-gradient(180deg,rgba(5,12,34,.75) 0,rgba(5,12,34,.35) 45%,rgba(5,12,34,.9) 100%)}}
.ttl{{left:64px;top:170px;font-size:104px;line-height:1;color:#fff}}
.kk3{{left:64px;top:296px}}
.ph{{width:316px;height:640px;border-radius:44px;background:#0a0f1f;padding:12px;box-shadow:0 30px 60px rgba(0,0,0,.6),inset 0 0 0 2px rgba(255,255,255,.18)}}
.ph img{{width:292px;height:616px;object-fit:cover;border-radius:34px;display:block}}
.row{{left:0;right:0;top:380px;display:flex;justify-content:center;gap:34px}}
.list{{left:64px;right:64px;top:1100px;display:flex;flex-wrap:wrap;gap:14px}}
.list span{{background:rgba(255,255,255,.95);color:{INK};font-weight:800;font-size:25px;padding:12px 20px;clip-path:polygon(0 0,100% 0,96% 100%,0 100%)}}
"""
    ph = "".join(f'<div class=ph style="transform:translateY({[40, 0, 40][k]}px) rotate({[-3, 0, 3][k]}deg)"><img src="{IMG(p)}"></div>' for k, p in enumerate(phones))
    body = f"""<div class="a bg"></div><div class="a sh"></div>{hd(3)}
<div class="a ttl A nw">GÜN BOYU STORY</div><div class="a kk kk3 nw">07.00 – 02.00 ARASI, İKİ SAATTE BİR TARAMA</div>
<div class="a row">{ph}</div>
<div class="a list"><span>Son dakika</span><span>Maç sonuçları</span><span>Derbi günleri</span><span>Nakavtlar & rekorlar</span><span>Tarihte bugün</span></div>
{foot()}"""
    return page(body, css, "#050c22", ("1", ".05"))


# 4 — TÜM SPORLAR: organizasyon logoları ızgarası (beyaz dergi kâğıdı)
def p4():
    comps = ["super-lig", "sampiyonlar-ligi", "premier-league", "la-liga", "euroleague", "nba", "formula-1", "ufc", "olimpiyat", "wimbledon", "fifa", "serie-a"]
    comps = [c for c in comps if (R / "brand" / "logos" / "comp" / f"{c}.svg").exists()][:12]
    css = CSS + f"""
.bg{{inset:0;background:url({T['kagit']}) center/cover}}
.blk{{left:0;top:0;width:1080px;height:470px;background:{BL};clip-path:polygon(0 0,100% 0,100% 78%,0 100%)}}
.ttl{{left:64px;top:170px;font-size:120px;line-height:1;color:#fff}}
.kk4{{left:64px;top:304px}}
.grid{{left:64px;right:64px;top:520px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}}
.grid div{{height:150px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(10,20,48,.12);border-top:6px solid {GREEN}}}
.grid img{{max-width:170px;max-height:96px}}
.note{{left:64px;right:64px;top:1060px;color:{INK};font-size:36px;font-weight:700;line-height:1.25}}
.note b{{color:{BL}}}
"""
    g = "".join(f'<div><img src="{COMP(c)}"></div>' for c in comps)
    body = f"""<div class="a bg"></div><div class="a blk"></div>{hd(4)}
<div class="a ttl A nw">TÜM SPORLAR</div><div class="a kk kk4 nw">ÖNCE TÜRKİYE · SONRA DÜNYA</div>
<div class="a grid">{g}</div>
<div class="a note">Futboldan basketbola, voleyboldan F1 ve UFC'ye. <b>Her bilgi iki kaynakla doğrulanır.</b></div>
{foot(INK)}"""
    return page(body, css, "#f3f1ea", ("0", ".06"))


# 5 — TAKİP ET: profil kartı, büyük handle, adımlar
def p5():
    css = CSS + f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}
.blok{{left:0;top:230px;width:1080px;height:760px;background:{GREEN};opacity:.82;clip-path:polygon(0 4%,100% 0,100% 96%,0 100%)}}
.blok2{{left:0;top:230px;width:1080px;height:760px;background:url({T['arsiv']}) center/cover;mix-blend-mode:multiply;opacity:.5;clip-path:polygon(0 4%,100% 0,100% 96%,0 100%)}}
.card{{left:50%;top:300px;width:820px;margin-left:-410px;background:#fff;color:{INK};padding:40px 44px;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.top{{display:flex;align-items:center;gap:30px}}
.top img{{width:150px;height:150px;border-radius:50%;box-shadow:0 0 0 6px #fff,0 0 0 10px #E1306C}}
.nm{{font-size:46px;font-weight:800}}.nm small{{display:block;font-size:24px;font-weight:600;color:#5b6475;margin-top:6px}}
.btn{{margin-top:34px;background:{BL};color:#fff;text-align:center;font-weight:800;font-size:36px;padding:22px;letter-spacing:.06em}}
.steps{{left:64px;right:64px;top:1030px;display:flex;justify-content:space-between;color:{CREAM}}}
.steps div{{width:300px}}.steps b{{display:block;font-family:Anton;font-size:64px;line-height:1;color:{CREAM}}}
.steps span{{font-size:26px;font-weight:700;line-height:1.25}}
.big{{left:64px;top:720px;font-size:112px;line-height:1;color:{CREAM};text-shadow:8px 8px 0 rgba(6,40,24,.85)}}
.bio{{left:64px;top:850px;color:{CREAM};font-size:30px;font-weight:700}}
"""
    body = f"""<div class="a bg"></div><div class="a blok"></div><div class="a blok2"></div>{hd(5, CREAM)}
<div class="a card"><div class=top><img src="{LOGO}"><div class=nm>forkasarena<small>Forkas Arena · Spor</small></div></div><div class=btn>TAKİP ET</div></div>
<div class="a big A nw">@FORKASARENA</div>
<div class="a bio nw">Bir forkas.app kuruluşu</div>
<div class="a steps"><div><b>01</b><span>Takip et</span></div><div><b>02</b><span>Bildirimleri aç</span></div><div><b>03</b><span>Arkadaşına gönder</span></div></div>
{foot(CREAM, "SPOR BURADA")}"""
    return page(body, css, "#0a3a22", ("1", ".06"))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / "posts" / "tanitim-yayindayiz"); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for i, fn in enumerate((p1, p2, p3, p4, p5), 1):
            pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(fn()); pg.wait_for_timeout(400)
            for w in pg.evaluate(V.CHECK_JS): print(f"UYARI {i}: {w}")
            f = out / f"{i:02d}-yayindayiz.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=93); pg.close(); print(f)
        b.close()
