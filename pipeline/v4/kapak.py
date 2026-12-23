"""Forkas Arena — MASTER CAROUSEL COVER SYSTEM (Buğra brief'i, 13 Ara 2026 17:02).
Üç köşe için tekrar kullanılabilir kapak şablonu: SABİT katmanlar (logo, köşe adı, ana renk, font, grid, imza)
+ DEĞİŞKEN alanlar (spec). Şartname: docs/kapak-sistemi.md.
Kullanım: python3 pipeline/v4/kapak.py spec.json çıktı/   spec: {"covers":[{"kose":"bulten|ekran|perde", ...}]}
Ayrıca tasarim.py --spec içinde "type":"master" sayfası olarak çağrılabilir."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tasarim as V
from tasarim import TR, T, CR, INK, GREEN, CREAM, crest, uri, D, page
from playwright.sync_api import sync_playwright

# ---------------- SABİT: ana renkler (brief §2–4) ----------------
BULTEN = "#1E3A8A"; EKRAN = "#FFFFFF"; PERDE = "#2ECC71"
NAVY_D = "#0B1F4D"; GREEN_D = "#0B4A2B"
SAHNE = {  # Arena Bülten: içeriğe göre değişen arka plan detayı
    "futbol": uri(D / "stadyum-gece.jpg"), "voleybol": uri(D / "salon-voleybol.jpg"),
    "basketbol": uri(D / "salon-basketbol.jpg"), "genel": uri(D / "yayin-lacivert.jpg")}


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def imza(kose, col, no=None):
    """SABİT marka imzası (alt bant, y=1262–1306): sol @FORKASARENA · KÖŞE, sağ sayı/KAYDIR."""
    r = f"NO. {esc(no)} · KAYDIR →" if no else "KAYDIR →"
    return (f'<div class=sig style="color:{col}"><span><b>@FORKASARENA</b> · {kose}</span><span>{r}</span></div>')


SIG_CSS = """.sig{position:absolute;left:64px;right:64px;top:1262px;height:44px;display:flex;justify-content:space-between;align-items:center;
 font-size:17px;font-weight:700;letter-spacing:.18em;border-top:1px solid currentColor;padding-top:14px;z-index:40}
.sig b{font-weight:800}.src{position:absolute;left:64px;top:1220px;font-size:15px;font-weight:600;letter-spacing:.04em;opacity:.7;z-index:40}"""


def logo_slot(team, size, ring="#fff"):
    """DEĞİŞKEN takım logosu alanı; logo yoksa marka içinde monogram rozeti (uydurma logo değil, isim kısaltması)."""
    u = CR(team) if team else None
    if u:
        return crest(team, size, ring)
    ws = team.replace("-", " ").split(); mono = TR("".join(w[0] for w in ws[:3]) if len(ws) > 1 else ws[0][:3])
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{ring};display:flex;align-items:center;justify-content:center;'
            f'flex:none;box-shadow:0 10px 30px rgba(0,0,0,.45);font-family:Anton;font-size:{int(size * .36)}px;color:{BULTEN}">{esc(mono)}</div>')


# =====================================================================================
# ARENA BÜLTEN — MASTER COVER  (ana renk #1E3A8A · broadcast)
#   SABİT: başlık bloğu (64,56) · tarih alanı (64,168) · ana renk paneli · font sistemi · imza (y1262)
#   DEĞİŞKEN: sahne (futbol/voleybol/basketbol/genel) · manşet (64,204; Anton 96; tek satır) · kahraman alanı
#             (y330–740: skor ya da saat) · takımlar (y760) · bilgi bandı (y902) · bugün şeridi (y1060) · etiket
# =====================================================================================
def bulten_ozet(c):
    """Bülten kapağı, ÖZET modu (Buğra, 13 Ara 21:55): tek maç skoru yerine genel manşet + küçük puntoda günün önemli olayları.
    events[]: {logos[], label, t, d} — logo yalnız kütüphanede varsa (uydurma/monogram yok). En çok 5 olay; satırlar sayfayı doldurur."""
    tk = c.get("ticker"); evs = c.get("events", [])[:5]
    def lg(t, s): return crest(t, s, "#fff") if CR(t) else ""
    rows = "".join(
        f'<div class=ev><div class=lg>{"".join(lg(t, 64) for t in e.get("logos", []))}</div>'
        f'<div class=tx><small class=nw>{esc(e.get("label", ""))}</small><b class="nw one">{esc(e["t"])}</b>'
        f'{f"<span class=nw>{esc(e[chr(100)])}</span>" if e.get("d") else ""}</div></div>' for e in evs)
    css = f"""{SIG_CSS}
.bg{{inset:0;background:url({SAHNE[c.get('sahne', 'futbol')]}) center/cover}}
.sh{{inset:0;background:linear-gradient(180deg,rgba(6,14,40,.45) 0,rgba(6,14,40,.55) 22%,rgba(8,20,58,.88) 40%,rgba(8,20,58,.96) 100%)}}
.date{{left:64px;top:148px;display:flex;align-items:center;gap:14px;color:#fff;font-weight:800;font-size:21px;letter-spacing:.22em}}
.ttl{{left:64px;top:176px;font-family:Anton;font-size:104px;line-height:1;color:#fff}}
.hl{{left:64px;top:306px;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.26em}}
.evs{{left:64px;right:64px;top:358px;bottom:{330 if tk else 150}px;display:flex;flex-direction:column;gap:20px}}
.ev{{flex:1;display:flex;align-items:center;gap:22px;padding:0 28px;background:rgba(6,14,40,.78);border-left:8px solid {GREEN};min-height:0}}
.ev .lg{{display:flex;gap:10px;flex:none}}
.ev .tx{{display:flex;flex-direction:column;gap:6px;min-width:0}}
.ev small{{color:{GREEN};font-weight:800;font-size:18px;letter-spacing:.2em;text-transform:uppercase}}
.ev b{{color:#fff;font-weight:800;font-size:36px;line-height:1.1}}
.ev span{{color:rgba(255,255,255,.78);font-weight:600;font-size:23px;overflow:hidden;text-overflow:ellipsis}}
.tick{{left:0;right:0;top:1046px;height:150px;background:{GREEN};color:{INK};display:flex;align-items:center;padding:0 64px;gap:26px;clip-path:polygon(0 18%,100% 0,100% 100%,0 100%)}}
.tick .t{{font-family:Anton;font-size:84px;line-height:1;padding-top:16px;white-space:nowrap}}
.tick .m{{display:flex;flex-direction:column;gap:6px;padding-top:18px;min-width:0}}
.tick small{{font-size:18px;font-weight:800;letter-spacing:.22em;white-space:nowrap}}
.tick span{{font-size:28px;font-weight:800;white-space:nowrap}}
.tick .cr{{margin-left:auto;display:flex;padding-top:16px;flex:none;gap:8px}}
"""
    tcr = "".join(lg(t, 74) for t in (tk or {}).get("crests", []))
    body = f"""<div class="a bg"></div>{foto_bg(c, "bulten")}<div class="a sh"></div>
{V.hd("BÜLTEN", GREEN, "#fff", esc(c.get('tag', '')), "#fff", NAVY_D, c.get('comps', []), [(esc(c['date']), GREEN, INK)])}
<div class="a ttl nw one">{esc(c['title'])}</div>
{f'<div class="a hl nw">{esc(c["hero_label"])}</div>' if c.get('hero_label') else ''}
<div class="a evs">{rows}</div>
{f'''<div class="a tick"><span class=t>{esc(tk['time'])}</span><div class=m><small>{esc(tk['label'])}</small><span class=one>{esc(tk['text'])}</span></div><div class=cr>{tcr}</div></div>''' if tk else ''}
<div class=src style="color:#fff">Kaynak: {esc(c.get('source', ''))}{foto_atif(c)}</div>{imza("BÜLTEN", "#fff", c.get('no'))}"""
    return page(body, css, NAVY_D, ("1", ".06"))


def bulten_manset(c):
    """Bülten kapağı, MANŞET modu (Buğra, 18 Ara: "kapak sayfasıyla günün özeti çok benzer oluyor").
    Dergi kapağı gibi: üstte net, renkli fotoğraf; üzerinde günün TEK büyük olayının dev manşeti; altta yan yana
    en çok 3 kısa "bu sayıda" kartı (büyük rakam + tek satır); en altta bu akşamın şeridi. Liste görünümü Günün Özeti'nde kalır.
    manset: {kicker, title (TEK SATIR; punto uzunluğa göre otomatik küçülür, düzen sabit), logos[], skor, alt}; teasers: [{logos[], big, t}] (≤3)."""
    # SADE MANŞET (Buğra, 20 Ara: "spor gündemi… çok yazı olmuş… ortada 2 tane büyük kocaman yazı kargaşasını kaldıralım"):
    # varsayılan "sade": SPOR GÜNDEMİ tek dev başlık; günün manşeti hemen altında BÜYÜK HARF ama küçük punto ve farklı renkte.
    # "manset_renk": "yesil" (manşet yeşil, başlık beyaz — varsayılan) | "ters" (SPOR GÜNDEMİ yeşil, manşet beyaz). Eski düzen: "manset_stil":"buyuk".
    tk = c.get("ticker"); m = c["manset"]; ts = c.get("teasers", [])[:3]
    sade = c.get("manset_stil", "sade") == "sade"; ters = c.get("manset_renk") == "ters"
    def lg(t, s): return crest(t, s, "#fff") if CR(t) else ""
    u = foto_url(c)
    # SABİT DÜZEN (Buğra, 18 Ara: "görünümler, mizan hep aynı olmalı"): manşet tek satır, yeri sabit; yalnız punto uzunluğa göre küçülür
    fs = int(min(92, 952 / max(1, len(m['title'])) / .47))
    if sade: fs = int(min(58, 952 / max(1, len(m['title'])) / .47))
    tz = "".join(f'<div class=tz><div class=tl>{"".join(lg(x, 52) for x in e.get("logos", []))}</div>'
                 f'<b class=nw>{esc(e["big"])}</b><span>{esc(e["t"])}</span></div>' for e in ts)
    css = f"""{SIG_CSS}
.ph{{left:0;top:0;width:1080px;height:800px;background:url({u}) center/cover;filter:contrast(1.06) saturate(1.05)}}
.phs{{left:0;top:0;width:1080px;height:810px;background:linear-gradient(180deg,rgba(6,14,40,.85) 0,rgba(6,14,40,.55) 22%,rgba(6,14,40,.2) 32%,rgba(6,14,40,.45) 44%,rgba(8,20,58,.88) 74%,{NAVY_D} 100%)}}
.low{{left:0;top:800px;right:0;bottom:0;background:{NAVY_D}}}
.mk{{left:64px;top:456px;display:flex;align-items:center;gap:14px;background:rgba(6,14,40,.88);padding:9px 16px 9px 0;color:{GREEN};font-weight:800;font-size:22px;letter-spacing:.26em}}
.mk:before{{content:"";width:44px;height:4px;background:{GREEN}}}
.mt{{left:64px;right:64px;top:510px;height:110px;display:flex;align-items:center;white-space:nowrap;font-family:Anton;font-size:{fs}px;line-height:1;color:#fff;text-shadow:0 8px 36px rgba(0,0,0,.55)}}
.ms{{left:64px;top:650px;display:flex;align-items:center;gap:14px;color:#fff;font-weight:800;font-size:30px}}
.ms .sk{{background:#fff;color:{NAVY_D};padding:6px 16px;font-family:Anton;font-size:30px;letter-spacing:.04em}}
.gt{{left:64px;top:176px;font-family:Anton;font-size:104px;line-height:1;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.5)}}
.bs{{left:64px;top:770px;color:rgba(255,255,255,.6);font-weight:800;font-size:17px;letter-spacing:.3em}}
.fa{{right:64px;top:770px;color:rgba(255,255,255,.55);font-weight:700;font-size:15px;letter-spacing:.2em}}
.tzs{{left:64px;right:64px;top:806px;height:214px;display:flex;gap:0}}
.tz{{flex:1;min-width:0;padding:22px 26px 18px;display:flex;flex-direction:column;gap:8px;position:relative;background:linear-gradient(180deg,rgba(30,58,138,.42) 0,rgba(30,58,138,0) 100%);border-top:2px solid rgba(255,255,255,.18)}}
.tz:first-child{{padding-left:0;background:linear-gradient(180deg,rgba(30,58,138,.42) 0,rgba(30,58,138,0) 100%) 26px 0/100% 100% no-repeat}}
.tz:before{{content:'';position:absolute;left:0;top:-2px;width:72px;height:4px;background:{GREEN}}}
.tz:first-child:before{{left:0}}.tz+.tz:before{{left:26px}}
.tz+.tz{{border-left:1px solid rgba(255,255,255,.14)}}
.tz .tl{{display:flex;gap:8px;height:52px}}
.tz b{{font-family:Anton;font-size:62px;line-height:1;margin-top:4px;background:linear-gradient(176deg,#fff 0,#e9eef8 45%,#a9b8d4 60%,#fff 100%);-webkit-background-clip:text;color:transparent}}
.tz span{{color:rgba(255,255,255,.82);font-weight:700;font-size:21px;line-height:1.2}}
.tick{{left:0;right:0;top:1046px;height:150px;background:{GREEN};color:{INK};display:flex;align-items:center;padding:0 64px;gap:26px;clip-path:polygon(0 18%,100% 0,100% 100%,0 100%)}}
.tick .t{{font-family:Anton;font-size:84px;line-height:1;padding-top:16px;white-space:nowrap}}
.tick .m{{display:flex;flex-direction:column;gap:6px;padding-top:18px;min-width:0}}
.tick small{{font-size:18px;font-weight:800;letter-spacing:.22em;white-space:nowrap}}
.tick span{{font-size:28px;font-weight:800;white-space:nowrap}}
.tick .cr{{margin-left:auto;display:flex;padding-top:16px;flex:none;gap:8px}}
"""
    if sade:
        css += f"""
.phs{{background:linear-gradient(180deg,rgba(6,14,40,.9) 0,rgba(6,14,40,.8) 36%,rgba(6,14,40,.5) 52%,rgba(6,14,40,.2) 64%,rgba(8,20,58,.88) 86%,{NAVY_D} 100%)}}
.gt{{top:172px;color:{GREEN if ters else '#fff'}}}
.mk{{top:300px;background:none;padding:0;font-size:20px;color:{'#fff' if ters else GREEN};opacity:{'.8' if ters else '1'}}}
.mk:before{{background:{'#fff' if ters else GREEN}}}
.mt{{top:338px;height:70px;letter-spacing:.01em;color:{'#fff' if ters else GREEN};text-shadow:0 4px 22px rgba(0,0,0,.6)}}
.ms{{top:428px;font-size:26px;text-shadow:0 2px 14px rgba(0,0,0,.85),0 0 4px rgba(0,0,0,.6)}}
.mk{{text-shadow:0 2px 12px rgba(0,0,0,.9)}}
.ms .sk{{text-shadow:none;font-size:34px;padding:4px 16px}}  /* Buğra 21 Ara: beyaz kutudaki skor bulanık olmasın — gölge yok, net */
"""
    tcr = "".join(lg(t, 74) for t in (tk or {}).get("crests", []))
    ms = "".join(lg(x, 56) for x in m.get("logos", []))
    if m.get("skor"): ms += f'<span class=sk>{esc(m["skor"])}</span>'
    if m.get("alt"): ms += f'<span>{esc(m["alt"])}</span>'
    tick = ""
    if tk:
        tick = (f'<div class="a tick"><span class=t>{esc(tk["time"])}</span><div class=m><small>{esc(tk["label"])}</small>'
                f'<span class=one>{esc(tk["text"])}</span></div><div class=cr>{tcr}</div></div>')
    fa = f'<div class="a fa nw">{esc(TR(c["foto_alt"]))}</div>' if c.get("foto_alt") else ""
    body = f"""<div class="a low"></div><div class="a ph"></div><div class="a phs"></div>
{V.hd("BÜLTEN", GREEN, "#fff", esc(c.get('tag', '')), "#fff", NAVY_D, c.get('comps', []), [(esc(c['date']), f'rgba(8,21,47,.55);box-shadow:inset 0 0 0 2px {GREEN}', '#fff')])}
<div class="a gt nw one">{esc(TR(c.get('title') or 'SPOR GÜNDEMİ'))}</div>
<div class="a mk nw">{esc(TR(m.get('kicker', '')))}</div>
<div class="a mt nw one">{esc(TR(m['title']))}</div>
<div class="a ms nw">{ms}</div>{fa}
<div class="a bs nw">{esc(c.get('bs', 'BU SAYIDA'))}</div>
<div class="a tzs">{tz}</div>{tick}
<div class=src style="color:#fff">Kaynak: {esc(c.get('source', ''))}{foto_atif(c)}</div>{imza("BÜLTEN", "#fff", c.get('no'))}"""
    return page(body, css, NAVY_D, ("1", ".06"))


def bulten(c):
    hero = c.get("hero", "skor")
    if hero == "manset":
        return bulten_manset(c)
    if hero == "ozet":
        return bulten_ozet(c)
    h, a = c["home"], c["away"]
    big = (lambda s: f'{esc(s.split("-")[0])}<em>–</em>{esc(s.split("-")[1])}')(c["score"]) if hero == "skor" else esc(c["time"])
    chips = "".join(f'<span class="chip nw">{esc(g.rsplit(" ", 1)[0])} <b>{esc(g.rsplit(" ", 1)[1])}</b></span>' for g in c.get("chips", []))
    tk = c.get("ticker")
    css = f"""{SIG_CSS}
.bg{{inset:0;background:url({SAHNE[c.get('sahne', 'futbol')]}) center/cover}}
.sh{{inset:0;background:linear-gradient(180deg,rgba(6,14,40,.35) 0,rgba(6,14,40,0) 22%,rgba(6,14,40,.2) 46%,rgba(8,20,58,.95) 66%)}}
.panel{{left:0;top:0;width:118px;height:1350px;background:{BULTEN};}}
.panel i{{position:absolute;left:46px;top:330px;writing-mode:vertical-rl;transform:rotate(180deg);font-weight:800;font-size:18px;letter-spacing:.5em;color:rgba(255,255,255,.55)}}
.date{{left:64px;top:148px;display:flex;align-items:center;gap:14px;color:#fff;font-weight:800;font-size:21px;letter-spacing:.22em}}
.date b{{background:{GREEN};color:{INK};padding:5px 10px;letter-spacing:.16em}}
.ttl{{left:64px;top:176px;font-family:Anton;font-size:88px;line-height:1;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.5)}}
.hero{{left:0;right:0;top:{370 if hero == 'skor' else 396}px;text-align:center;font-family:Anton;font-size:{400 if hero == 'skor' else 300}px;line-height:.86;letter-spacing:-.02em;
 background:linear-gradient(176deg,#fff 0,#e9eef8 38%,#9fb0cf 52%,#fff 64%,#c9d3e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 24px 40px rgba(0,0,0,.55))}}
.hero em{{font-style:normal;background:linear-gradient(176deg,#7dffb4,{GREEN} 55%,#0f8a47);-webkit-background-clip:text;color:transparent;margin:0 .03em}}
.hl{{left:0;right:0;top:306px;text-align:center;color:{GREEN};font-weight:800;font-size:20px;letter-spacing:.3em}}
.tm{{top:772px;display:flex;align-items:center;gap:18px}}
.tm span{{font-family:Anton;font-size:38px;color:#fff;letter-spacing:.04em;white-space:nowrap}}
.band{{left:0;right:0;top:902px;height:118px;background:linear-gradient(90deg,{NAVY_D},{BULTEN});border-top:5px solid {GREEN};display:flex;align-items:center;padding:0 64px;gap:24px;overflow:hidden}}
.band .l{{font-size:19px;font-weight:800;letter-spacing:.2em;color:{GREEN};white-space:nowrap}}
.chip{{display:flex;align-items:baseline;gap:10px;color:#fff;font-size:27px;font-weight:700}}
.chip b{{font-family:'IBM Plex Mono';font-size:22px;color:{INK};background:{GREEN};padding:3px 9px;border-radius:3px}}
.tick{{left:0;right:0;top:1046px;height:150px;background:{GREEN};color:{INK};display:flex;align-items:center;padding:0 64px;gap:26px;clip-path:polygon(0 18%,100% 0,100% 100%,0 100%)}}
.tick .t{{font-family:Anton;font-size:84px;line-height:1;padding-top:16px;white-space:nowrap}}
.tick .m{{display:flex;flex-direction:column;gap:6px;padding-top:18px;min-width:0}}
.tick small{{font-size:18px;font-weight:800;letter-spacing:.22em;white-space:nowrap}}
.tick span{{font-size:28px;font-weight:800;white-space:nowrap}}
.tick .cr{{margin-left:auto;display:flex;padding-top:16px;flex:none}}
"""
    tcr = "".join(logo_slot(t, 74) if k == 0 else f'<div style="margin-left:-14px">{logo_slot(t, 74)}</div>' for k, t in enumerate((tk or {}).get("crests", [])))
    body = f"""<div class="a bg"></div>{foto_bg(c, "bulten")}<div class="a sh"></div>
{V.hd("BÜLTEN", GREEN, "#fff", esc(c.get('tag', '')), "#fff", NAVY_D, c.get('comps', []), [(esc(c['date']), GREEN, INK)])}
<div class="a ttl nw one">{esc(c['title'])}</div>
{f'<div class="a hl nw">{esc(c["hero_label"])}</div>' if c.get('hero_label') else ''}
<div class="a hero nw">{big}</div>
<div class="a tm" style="left:64px">{logo_slot(h, 96)}<span>{esc(TR(h))}</span></div>
<div class="a tm" style="right:64px"><span>{esc(TR(a))}</span>{logo_slot(a, 96)}</div>
<div class="a band"><span class=l>{esc(c.get('band_label', 'GOLLER'))}</span>{chips}</div>
{f'''<div class="a tick"><span class=t>{esc(tk['time'])}</span><div class=m><small>{esc(tk['label'])}</small><span class=one>{esc(tk['text'])}</span></div><div class=cr>{tcr}</div></div>''' if tk else ''}
<div class=src style="color:#fff">Kaynak: {esc(c.get('source', ''))}{foto_atif(c)}</div>{imza("BÜLTEN", "#fff", c.get('no'))}"""
    return page(body, css, NAVY_D, ("1", ".06"))


# =====================================================================================
# DEV EKRAN — MASTER COVER  (ana renk #FFFFFF · istatistik dergisi)
#   SABİT: beyaz/krem kâğıt · lacivert eğik blok (y0–640) · ÖZEL DOSYA/GÜNÜN RAKAMI etiketi (64,172) · seri no folyosu (sağ, y1036)
#          · kayıt işaretleri · imza
#   DEĞİŞKEN: rakam (dokulu; doku = sahneye göre çim/parke/kanvas) · birim (2 satır) · aralık · cümle (64,820) · künye (730,826)
#             · grafik detay: "zaman_cizelgesi" | "saat" | "yuzde" | yok
# =====================================================================================
def _grafik(g):
    if not g: return ""
    t = g["tur"]
    if t == "zaman_cizelgesi":
        x0, x1, tot = 64, 1016, g.get("toplam", 90)
        X = lambda m: x0 + (x1 - x0) * m / tot
        a, b = g.get("vurgu", [0, 0])
        ticks = "".join(f'<div class=a style="left:{X(m)}px;top:{28 if m % 45 else 18}px;width:1px;height:{16 if m % 45 else 36}px;background:{INK};opacity:.5"></div>' for m in range(0, tot + 1, 5))
        marks = "".join(f'<div class=a style="left:{X(m) - 2}px;top:0;width:4px;height:70px;background:{INK if a <= m <= b else "#9aa4b8"}"></div>'
                        f'<div class="a M nw" style="left:{X(m) - 50}px;top:{78 if k % 2 == 0 else 104}px;width:100px;text-align:center;font-size:17px;font-weight:600;color:{INK}">{m}\' {esc(n)}</div>'
                        for k, (m, n) in enumerate(g["isaretler"]))
        hot = f'<div class=a style="left:{X(a)}px;width:{X(b) - X(a)}px;top:20px;height:32px;background:{GREEN}"></div><div class="a M nw" style="left:{X(a)}px;width:{X(b) - X(a)}px;top:-26px;text-align:center;font-size:16px;font-weight:700;color:{GREEN}">{esc(g.get("vurgu_etiket", ""))}</div>' if b > a else ""
        return (f'<div class="a cap nw">{esc(g["etiket"])}</div><div class=a style="left:0;top:1090px;width:1080px;height:140px">'
                f'<div class=a style="left:64px;right:64px;top:28px;height:16px;background:#e3e1d8"></div>{hot}{ticks}{marks}</div>')
    if t == "saat":  # ör. raunt saati: değer / toplam saniye
        v, tot = g["deger"], g["toplam"]; frac = v / tot; R = 96; C = 2 * 3.14159 * R
        segs = "".join(f'<div class="a M nw" style="left:{250 + i * 150}px;top:1104px;font-size:17px;color:{INK};opacity:{1 if i == 0 else .4}">{esc(s)}</div>' for i, s in enumerate(g.get("bolumler", [])))
        return (f'<div class="a cap nw">{esc(g["etiket"])}</div>'
                f'<svg class=a style="left:64px;top:1070px" width=150 height=150 viewBox="0 0 230 230"><circle cx=115 cy=115 r={R} fill=none stroke="#e3e1d8" stroke-width=22 />'
                f'<circle cx=115 cy=115 r={R} fill=none stroke="{GREEN}" stroke-width=22 stroke-dasharray="{C * frac} {C}" transform="rotate(-90 115 115)"/>'
                f'<text x=115 y=128 text-anchor=middle font-family="IBM Plex Mono" font-size=38 font-weight=700 fill="{INK}">{esc(g["metin"])}</text></svg>'
                f'<div class=a style="left:250px;right:64px;top:1140px;height:16px;background:#e3e1d8"></div><div class=a style="left:250px;width:{(1016 - 250) * frac}px;top:1140px;height:16px;background:{GREEN}"></div>{segs}')
    if t == "yuzde":
        v = g["deger"]
        return (f'<div class="a cap nw">{esc(g["etiket"])}</div><div class=a style="left:64px;right:64px;top:1110px;height:40px;background:#e3e1d8"></div>'
                f'<div class=a style="left:64px;width:{952 * v / 100}px;top:1110px;height:40px;background:{GREEN}"></div>'
                f'<div class="a M" style="left:64px;top:1160px;font-size:18px;color:{INK}">%{v}</div>')
    return ""


def ekran(c):
    n = str(c["number"]); L = len(n)
    fs = 700 if L <= 2 else (520 if L == 3 else 400)
    u = c["unit"]
    doku = {"cim": f"url({T['cim']}) center 30%/cover", "parke": f"url({uri(D / 'salon-basketbol.jpg')}) center 80%/cover",
            "metal": "linear-gradient(172deg,#ffffff 0,#dfe5ef 34%,#8f9db8 50%,#f4f6fa 62%,#b9c3d6 100%)"}[c.get("doku", "cim")]
    if L == 2 and "1" not in n: fs = 580
    css = f"""{SIG_CSS}
.bg{{inset:0;background:url({T['kagit']}) center/cover}}
.blk{{left:0;top:0;width:1080px;height:640px;background:{BULTEN};clip-path:polygon(0 0,100% 0,100% 82%,0 100%)}}
.blk2{{left:0;top:0;width:1080px;height:640px;background:url({T['yayin']}) center/cover;opacity:.55;mix-blend-mode:multiply;clip-path:polygon(0 0,100% 0,100% 82%,0 100%)}}
.ht{{right:0;top:0;width:520px;height:560px;opacity:.22;background-image:radial-gradient(circle,#fff 32%,transparent 34%);background-size:14px 14px;-webkit-mask-image:linear-gradient(225deg,#000 0,transparent 70%)}}
.lbl{{left:64px;top:172px;display:flex;align-items:center;gap:16px;color:#fff;font-weight:800;font-size:20px;letter-spacing:.24em}}
.lbl b{{background:{GREEN};color:{INK};padding:6px 12px}}
.num{{left:34px;top:176px;font-family:Anton;font-size:{fs}px;line-height:.82;letter-spacing:-.045em;background:{doku};-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(14px 22px 0 rgba(10,20,48,.92)) drop-shadow(0 30px 40px rgba(0,0,0,.35))}}
.unit{{left:{640 if L <= 2 else 64}px;top:{210 if L <= 2 else 570}px;color:#fff;font-family:Anton;font-size:92px;line-height:.92}}
.unit span{{display:block;white-space:nowrap}}.unit .g{{color:{GREEN}}}
.rng{{left:640px;top:{414 if L <= 2 else 582}px;color:rgba(255,255,255,.82);font-family:'IBM Plex Mono';font-weight:600;font-size:21px;line-height:1.5}}
.line{{left:64px;top:820px;width:620px;color:{INK};font-size:42px;line-height:1.18;font-weight:700;letter-spacing:-.01em}}
.meta{{left:730px;top:826px;width:290px;color:{BULTEN};font-weight:800;font-size:19px;letter-spacing:.12em;line-height:1.6;border-left:4px solid {GREEN};padding-left:18px}}
.cap{{left:64px;top:1036px;color:{INK};font-weight:800;font-size:18px;letter-spacing:.22em}}
.folio{{right:64px;top:1036px;color:{INK};font-family:'IBM Plex Mono';font-size:17px;opacity:.7}}
.reg{{width:34px;height:34px;border:2px solid {INK};border-radius:50%;opacity:.35}}
.reg::before,.reg::after{{content:'';position:absolute;background:{INK}}}.reg::before{{left:15px;top:-8px;width:2px;height:48px}}.reg::after{{top:15px;left:-8px;height:2px;width:48px}}
.M{{font-family:'IBM Plex Mono'}}
"""
    body = f"""<div class="a bg"></div><div class="a blk"></div><div class="a blk2"></div>{foto_bg(c, "ekran")}<div class="a ht"></div>
{V.hd("DEV EKRAN", GREEN, "#fff", esc(c.get('tag', '')), "#fff", NAVY_D, c.get('comps', []), [("GÜNÜN RAKAMI", GREEN, INK)])}
<div class="a num nw">{esc(n)}</div>
<div class="a unit"><span class=one>{esc(u[0])}</span><span class="g one">{esc(u[1])}</span></div>
<div class="a rng nw">{c.get('range', '')}</div>
<div class="a line">{esc(c['line'])}</div>
<div class="a meta">{c.get('meta', '')}<div style="display:flex;gap:10px;margin-top:12px">{"".join(crest(t, 46) for t in c.get("crests", []) if CR(t))}</div></div>
<div class="a folio nw">NO. {esc(c['no'])} · {esc(c['date'])}</div>
{_grafik(c.get('grafik'))}
<div class="a reg" style="left:20px;top:760px"></div><div class="a reg" style="right:20px;top:760px"></div>
<div class=src style="color:{INK}">Kaynak: {esc(c.get('source', ''))}{foto_atif(c)}</div>{imza("DEV EKRAN", INK)}"""
    return page(body, css, "#f3f1ea", ("0", ".07"))


# =====================================================================================
# PERDE ARKASI — MASTER COVER  (ana renk #2ECC71 · belgesel / miras)
#   SABİT: arşiv yeşili zemin + #2ECC71 renk bloğu (0,250 → 760×760, eğik) · ARŞİV | BİLİYOR MUYDUN? etiketi (64,176) · alt imza yalnız "@FORKASARENA · PERDE ARKASI" (Buğra, 19 Ara: "biliyor muydun" yazısı olmasın)
#          · hikâye alanı (64,860; serif 46) · krem tarih bandı (y1130–1222) · imza
#   DEĞİŞKEN: yıl (kâğıt kesik, Anton) · olay başlığı (64,760; tek satır) · cümle · tarih+lokasyon · damga · motif
#             ("kupur" gazete kupürü | "halter" ağırlık diskleri | "kupa" kale filesi+kupür) · arma
# =====================================================================================
# ---------------------------------------------------------------- FOTOĞRAF (Buğra, 15 Ara: "görsel kullanımını atlama; boğucu olmadan")
# c["foto"] = brand/foto/<dosya> (pipeline/foto_al.py ile, lisans .json'da), c["foto_kaynak"] atıf. Köşeye göre işlenir:
#   perde  → arka planda soluk yeşil-sepya ton + sağda eğik ARŞİV BASKISI (beyaz kenar, bant, altyazı) kupürün yerine
#   bulten → lacivert ikili ton, üstte/altta karartma (yazılar okunur kalır)
#   ekran  → yalnız lacivert blok içinde, çarpma modunda
def foto_url(c):
    return uri(V.R / "brand" / "foto" / c["foto"]) if c.get("foto") else None


def foto_bg(c, ton):
    u = foto_url(c)
    if not u: return ""
    if ton == "perde":
        return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) sepia(.55) contrast(1.1) brightness(.7);opacity:.42;mix-blend-mode:luminosity"></div>'
                f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(6,40,24,.55),rgba(6,40,24,.25) 40%,rgba(6,40,24,.75))"></div>')
    if ton == "bulten":
        return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) contrast(1.15) brightness(.85)"></div>'
                f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(11,31,77,.93) 0,rgba(23,59,130,.62) 38%,rgba(23,59,130,.55) 58%,rgba(6,14,40,.96) 86%);mix-blend-mode:multiply"></div>'
                f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(6,14,40,.6) 0,transparent 28%,transparent 60%,rgba(6,14,40,.8))"></div>')
    if ton == "ekran":
        return (f'<div class=a style="left:0;top:0;width:1080px;height:640px;background:url({u}) center/cover;filter:grayscale(1) contrast(1.2);mix-blend-mode:multiply;opacity:.6;'
                f'clip-path:polygon(0 0,100% 0,100% 82%,0 100%)"></div>')
    return ""


def baski(c):
    """Perde Arkası: fotoğraf, arşivden çıkmış eğik bir baskı gibi (kupürün yerine)."""
    u = foto_url(c); alt = esc(c.get("foto_alt", ""))
    return (f'<div class=a style="left:560px;top:150px;width:470px;height:520px;background:#efe6cf;padding:18px 18px 64px;transform:rotate(4deg);'
            f'box-shadow:0 30px 50px rgba(0,0,0,.55),inset 0 0 40px rgba(120,90,40,.25)">'
            f'<div style="width:100%;height:100%;background:url({u}) center/cover;filter:grayscale(1) sepia(.45) contrast(1.15) brightness(.92)"></div>'
            f'<div style="position:absolute;left:22px;right:22px;bottom:16px;font-family:IBM Plex Mono;font-size:16px;color:#3b2f1a;letter-spacing:.04em;white-space:nowrap;overflow:hidden">{alt}</div></div>'
            f'<div class=a style="left:720px;top:132px;width:160px;height:44px;background:rgba(240,228,190,.75);transform:rotate(-5deg)"></div>')


def foto_atif(c):
    return f' · Foto: {esc(c["foto_kaynak"])}' if c.get("foto_kaynak") else ""


def _motif(m):
    if m == "halter":
        plates = ""
        for k, (r, col) in enumerate(((210, "#c8202f"), (180, "#1f4fbf"), (150, "#e8b923"), (120, "#2b2b2b"))):
            cx = 860 + k * 34
            plates += (f'<div class=a style="left:{cx - r}px;top:{480 - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;'
                       f'background:radial-gradient(circle at 40% 35%,rgba(255,255,255,.25),transparent 45%),{col};filter:saturate(.55) sepia(.3) brightness(.85);box-shadow:0 20px 40px rgba(0,0,0,.5),inset 0 0 0 10px rgba(0,0,0,.18)"></div>')
        return (f'<div class=a style="left:420px;top:466px;width:700px;height:28px;background:linear-gradient(180deg,#e9e9e9,#8a8a8a);box-shadow:0 10px 20px rgba(0,0,0,.4)"></div>'
                f'{plates}<div class=a style="left:{860 + 102 - 30}px;top:450px;width:60px;height:60px;border-radius:50%;background:#bbb;box-shadow:inset 0 0 0 8px #888"></div>')
    clip = (f'<img class=a src="{T["kupur"]}" style="left:600px;top:150px;width:420px;transform:rotate(5deg);filter:drop-shadow(0 26px 30px rgba(0,0,0,.55))">'
            f'<div class=a style="left:740px;top:140px;width:150px;height:44px;background:rgba(240,228,190,.72);transform:rotate(-6deg)"></div>')
    if m == "kupa":
        clip += f'<div class=a style="inset:0;background:url({T["filek"]}) center/cover;opacity:.07;mix-blend-mode:screen"></div>'
    return clip


def perde(c):
    st = c.get("stamp", ["", "", ""])
    css = f"""{SIG_CSS}
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}
.blok{{left:0;top:220px;width:760px;height:620px;background:{PERDE};opacity:.78;clip-path:polygon(0 0,100% 6%,94% 100%,0 100%)}}
.blok2{{left:0;top:220px;width:760px;height:620px;background:url({T['arsiv']}) center/cover;mix-blend-mode:multiply;opacity:.55;clip-path:polygon(0 0,100% 6%,94% 100%,0 100%)}}
.vig{{inset:0;background:radial-gradient(ellipse at 30% 40%,transparent 35%,rgba(3,24,14,.55) 100%)}}
.lbl{{left:64px;top:176px;display:flex;align-items:center;gap:16px;color:{CREAM};font-weight:800;font-size:21px;letter-spacing:.26em}}
.lbl b{{border:2px solid {CREAM};padding:6px 12px}}
.yr{{left:40px;top:250px;font-family:Anton;font-size:{400 if len(str(c['year'])) <= 4 else 280}px;line-height:.82;letter-spacing:-.03em;background:linear-gradient(180deg,#F4EBD6,#E2D4B2);
 -webkit-background-clip:text;color:transparent;filter:drop-shadow(10px 14px 0 rgba(6,40,24,.9)) drop-shadow(0 30px 40px rgba(0,0,0,.5))}}
.ev{{left:64px;top:660px;font-family:Anton;font-size:74px;line-height:1;color:{GREEN_D};background:{CREAM};padding:6px 16px 4px;box-shadow:8px 8px 0 rgba(6,40,24,.85)}}
.line{{left:64px;top:810px;width:600px;color:{CREAM};font-family:Inter,sans-serif;font-weight:700;font-size:40px;line-height:1.2;letter-spacing:-.01em;text-shadow:0 4px 20px rgba(0,0,0,.45)}}  /* Buğra 23 Ara: kapakta tırnaklı font yok, kısa tek cümle */
.stamp{{left:734px;top:760px;width:270px;height:270px;border-radius:50%;border:5px solid rgba(244,235,214,.85);color:rgba(244,235,214,.9);display:flex;flex-direction:column;
 align-items:center;justify-content:center;transform:rotate(-12deg);text-align:center;box-shadow:inset 0 0 0 15px rgba(244,235,214,.4)}}
.stamp small{{font-weight:800;font-size:17px;letter-spacing:.3em}}.stamp b{{font-family:Anton;font-size:62px;line-height:1;margin:6px 0}}
.date{{left:0;right:0;top:1100px;height:92px;background:{CREAM};color:{GREEN_D};display:flex;align-items:center;justify-content:space-between;padding:0 64px}}
.date span{{font-family:Anton;font-size:50px;white-space:nowrap}}.date em{{font-style:normal;font-weight:800;font-size:18px;letter-spacing:.22em;white-space:nowrap}}
"""
    body = f"""<div class="a bg"></div>{foto_bg(c, "perde")}{"" if c.get("foto") else _motif(c.get('motif', 'kupur'))}<div class="a blok"></div><div class="a blok2"></div><div class="a vig"></div>{baski(c) if c.get("foto") else ""}
{V.hd("PERDE ARKASI", CREAM, CREAM, esc(c.get('tag', '')), CREAM, GREEN_D, c.get('comps', []))}
<div class="a yr nw">{esc(c['year'])}</div>
<div class="a ev nw one">{esc(c['event'])}</div>
<div class="a line">{esc(c['line'])}</div>
<div class="a stamp"><small>{esc(st[0])}</small><b>{esc(st[1])}</b><small>{esc(st[2])}</small></div>
{f'<img class=a src="{CR(c["crest"])}" style="left:880px;top:1100px;width:0;height:0">' if False else ''}
<div class="a date"><span class=one>{esc(c['date'])}</span><em>{esc(c.get('date_right', ''))}</em></div>
<div class=src style="color:{CREAM}">Kaynak: {esc(c.get('source', ''))}{foto_atif(c)}</div>{imza("PERDE ARKASI", CREAM)}"""
    return page(body, css, GREEN_D, ("1", ".07"))


KOSE = {"bulten": bulten, "ekran": ekran, "perde": perde}


def html(c):
    return KOSE[c["kose"]](c)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for i, c in enumerate(spec["covers"], 1):
            pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.set_content(html(c)); pg.wait_for_timeout(300)
            pg.evaluate(V.FIT_JS)
            for w in pg.evaluate(V.CHECK_JS): print(f"UYARI {c.get('name', i)}: {w}")
            f = out / f"{c.get('name', f'{i:02d}')}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f)
        b.close()
