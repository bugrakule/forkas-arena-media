"""Forkas Arena v4 — STORY formatları (1080×1920), v4 sanat yönetimiyle (Buğra onayı 13 Ara 16:55).
Türler (spec "type"):
  sonuc   — maç sonucu: gece stadyumu, metalik dev skor, armalar, gol bandı
  flas    — son dakika / olay (dövüş, transfer, rekor): yayın paneli, dev rakam+birim, künye paneli
  macOnu  — maç önü / derbi günü: çapraz bölünme, taşan soluk armalar, saat, bilgi paneli
  liste   — toplu sonuçlar / günün maçları: eğik yayın şeritleri
  arsiv   — tarihte bugün / perde arkası anı: arşiv yeşili, kupür, kâğıttan kesik yıl, damga
Kullanım: python3 pipeline/v4/hikaye.py spec.json çıktı_klasörü
spec: {"slides":[{...}]}  — ortak alanlar: name, type, tag, comps[], kicker, title (TEK SATIR), source"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tasarim as V
from tasarim import TR, T, CR, NAVY, NAVY2, INK, GREEN, CREAM, crest, hd
from playwright.sync_api import sync_playwright

W, H = 1080, 1920
GRAIN = V.GRAIN.replace("width=1080 height=1350", f"width={W} height={H}").replace("width=1080 height=1350", f"width={W} height={H}")

CSS0 = V.BASE_CSS.replace("width:1080px;height:1350px", f"width:{W}px;height:{H}px") + """
.hd{top:96px}.ft{bottom:84px}
.kick{display:flex;align-items:center;gap:14px;font-weight:800;font-size:24px;letter-spacing:.24em;white-space:nowrap}
.kick b{width:48px;height:4px}
.ttl{font-family:Anton,Impact,sans-serif;line-height:1;white-space:nowrap}
.e{font-style:normal}
"""


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# INSTAGRAM GÜVENLİ ALAN (Buğra, 15 Ara — Tasarım Sistemi 2.0): önemli her öğe üstten ≥250, alttan ≥300, yanlardan ≥60 px içeride.
# Şablonlar 1080×1920 tuvalde 96–1836 bandına çizilir; FRONT işaretinden sonraki ön katman bu bandı
# 250–1620 aralığına ölçekleyerek taşır (k = 1370/1740). Arka plan katmanları (FRONT öncesi) tam ekran kalır.
# SAYFAYI VERİMLİ KULLAN (Buğra, 21 Ara: "aşağıyı biraz daha kullanalım… tüm hikayelerde sayfayı verimli kullanalım"):
# telefonda mesaj çubuğu görselin ALTINDA kalıyor → alt boşluk 270'ten 140'a indi; ön katman 220–1780 bandına büyür.
SAFE_TOP, SAFE_BOT, SAFE_SIDE = 220, 140, 60
K = (H - SAFE_TOP - SAFE_BOT) / (1836 - 96)
# YATAY GENİŞLETME (Buğra, 16 Ara): ön katman yatayda tam genişliği kullanır — sanal genişlik WV, ölçek sonrası
# içerik kenarı tam SAFE_SIDE'a (60px) oturur; dikey bant (250–1620) aynen korunur.
TX = SAFE_SIDE - 64 * K
WV = (W - 2 * TX) / K
SAFE_CSS = (f".safe{{position:absolute;left:0;top:0;width:{WV:.1f}px;height:{H}px;transform-origin:0 0;"
            f"transform:translate({TX:.1f}px,{SAFE_TOP - 96 * K:.1f}px) scale({K:.4f});z-index:30}}"
            ".safe .ft{font-size:22px}")
FRONT = "<!--FRONT-->"


# SPORA GÖRE ARKA PLAN (Buğra, 16 Ara): basketbol hikâyesinde futbol sahası olmaz. spec "spor" (futbol/basketbol/voleybol/genel)
# verilmezse etiket + comps'tan çıkarılır. Futbol dışı sporlarda stadyum dokusu kullanılmaz.
_SAHNE = {"basketbol": "salon-basketbol.jpg", "voleybol": "salon-voleybol.jpg", "genel": "yayin-lacivert.jpg"}
_IPUCU = {"basketbol": ("euroleague", "eurocup", "nba", "bcl", "basketbol", "basketball", "fiba", "bsl", "potada"),
          "voleybol": ("voleybol", "volleyball", "cev", "fivb", "vnl", "sultanlar", "efeler"),
          "genel": ("ufc", "boks", "mma", "tenis", "atp", "wta", "f1", "formula", "golf", "atletizm", "yüzme", "güreş", "halter")}


def spor(s):
    if s.get("spor"):
        return s["spor"]
    txt = " ".join([str(s.get("tag", "")), " ".join(map(str, s.get("comps", []))), str(s.get("kicker", ""))]).lower()
    for k, ws in _IPUCU.items():
        if any(w in txt for w in ws):
            return k
    return "futbol"


def sahne_bg(s, futbol_key):
    sp = spor(s)
    if sp == "futbol":
        return T[futbol_key]
    return V.uri(V.D / _SAHNE[sp])


def page(body, css, bg, grain=("1", ".06")):
    back, front = body.split(FRONT, 1) if FRONT in body else ("", body)
    return (f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{CSS0}{css}{SAFE_CSS}</style></head>"
            f"<body style=\"background:{bg}\">{back}<div class=safe>{front}</div>{GRAIN.format(c=grain[0], o=grain[1])}</body></html>")


def foto(s, ton="lacivert"):
    """Telifsiz fotoğraf katmanı (spec "foto": brand/foto/<dosya>, "foto_kaynak": atıf). Lacivert ikili ton + alttan karartma;
    yazılar fotoğrafın üstüne binmesin diye üst/alt degrade. Gerçek kişi fotoğrafı yalnız serbest lisansla ve atıfla."""
    f = s.get("foto")
    if not f: return ""
    try:   # NETLİK (Buğra, 18 Ara): 1080x1920'ye 1.3 kattan fazla büyütülen foto bulanık görünür → orijinali indir
        from PIL import Image as _I
        _w, _h = _I.open(V.R / "brand" / "foto" / f).size
        if max(1080 / _w, 1920 / _h) > 1.3:
            print(f"UYARI: foto düşük çözünürlük ({_w}x{_h}, x{max(1080 / _w, 1920 / _h):.1f} büyütme) → python3 pipeline/foto_orijinal.py brand/foto/{f.rsplit('.', 1)[0]}.json")
    except Exception: pass
    u = V.uri(V.R / "brand" / "foto" / f)
    if ton == "yesil":   # arsiv: sepya, yeşil zemine gömülü
        return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) sepia(.55) contrast(1.1) brightness(.7);opacity:.4;mix-blend-mode:luminosity"></div>')
    if ton == "tablo":   # puan: tablonun arkasında, çok geride
        return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) contrast(1.1) brightness(.7);opacity:.3;mix-blend-mode:luminosity"></div>'
                f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(6,14,40,.5) 0,rgba(6,14,40,.75) 30%,rgba(6,14,40,.75) 85%,rgba(6,14,40,.9) 100%)"></div>')
    return (f'<div class=a style="inset:0;background:url({u}) center/cover;filter:grayscale(1) contrast(1.15) brightness(.8)"></div>'
            f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(11,31,77,.92) 0,rgba(23,59,130,.55) 35%,rgba(23,59,130,.45) 55%,rgba(6,14,40,.96) 80%);mix-blend-mode:multiply"></div>'
            f'<div class=a style="inset:0;background:linear-gradient(180deg,rgba(6,14,40,.55) 0,transparent 30%,transparent 55%,rgba(6,14,40,.85) 85%)"></div>')


def head(s, kose_col=GREEN, txt="#fff", tag_bg="#fff", tag_col=NAVY2):
    return hd(s.get("kose", "GÜNDEM"), kose_col, txt, esc(s.get("tag", "")), tag_bg, tag_col, s.get("comps", []))


def foot(s, col="#fff"):
    return f'<div class=ft style="color:{col}"><span style="opacity:.72">Kaynak: {esc(s.get("source", ""))}{(" · Foto: " + esc(s["foto_kaynak"])) if s.get("foto_kaynak") else ""}</span><span style="font-weight:800;letter-spacing:.2em;opacity:.8">@FORKASARENA</span></div>'


def kick(s, col=GREEN, top=196):
    return f'<div class="a kick" style="left:64px;top:{top}px;color:{col}"><b style="background:{col}"></b>{esc(s.get("kicker", ""))}</div>'


# ---------------------------------------------------------------- sonuc
def sonuc(s):
    h, a = s["home"], s["away"]; hs, as_ = s["score"].split("-")
    goals = s.get("goals", [])  # ["Batrakov 17'", ...]
    chips = "".join(f'<span class="chip nw">{esc(g.rsplit(" ", 1)[0])} <b>{esc(g.rsplit(" ", 1)[1])}</b></span>' for g in goals)
    css = f"""
.bg{{inset:0;background:url({sahne_bg(s, 'stad')}) center top/auto 1920px}}
.sh{{inset:0;background:linear-gradient(180deg,rgba(5,12,34,.35) 0,rgba(5,12,34,0) 18%,rgba(5,12,34,.25) 42%,rgba(5,12,34,.96) 62%)}}
.ttl{{left:64px;top:262px;font-size:106px;color:#fff}}
.score{{left:0;right:0;top:420px;text-align:center;font-family:Anton;font-size:520px;line-height:.86;letter-spacing:-.02em;
 background:linear-gradient(176deg,#fff 0,#e9eef8 38%,#9fb0cf 52%,#fff 64%,#c9d3e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 24px 40px rgba(0,0,0,.55))}}
.score em{{font-style:normal;background:linear-gradient(176deg,#7dffb4,{GREEN} 55%,#0f8a47);-webkit-background-clip:text;color:transparent;margin:0 .03em}}
.tms{{left:64px;right:64px;top:990px;display:flex;justify-content:space-between}}
.tm{{display:flex;flex-direction:column;align-items:center;gap:20px;width:440px}}
.tm span{{font-family:Anton;font-size:52px;color:#fff;white-space:nowrap;letter-spacing:.02em}}
.gb{{left:0;right:0;top:1380px;padding:34px 64px;background:linear-gradient(90deg,rgba(11,31,77,.96),rgba(23,59,130,.92));border-top:6px solid {GREEN};
 display:flex;flex-wrap:wrap;gap:18px 30px;align-items:center}}
.gb .l{{width:100%;font-weight:800;font-size:21px;letter-spacing:.24em;color:{GREEN}}}
.chip{{display:flex;align-items:baseline;gap:10px;color:#fff;font-size:36px;font-weight:700}}
.chip b{{font-family:'IBM Plex Mono';font-size:28px;color:{INK};background:{GREEN};padding:3px 10px;border-radius:3px}}
.nt{{left:64px;right:64px;top:1640px;color:#fff;font-size:40px;font-weight:700;line-height:1.25}}
"""
    body = f"""<div class="a bg"></div>{foto(s)}<div class="a sh"></div>{FRONT}{head(s)}{kick(s)}
<div class="a ttl one" style="left:64px">{esc(s['title'])}</div>
<div class="a score nw">{hs}<em>–</em>{as_}</div>
<div class="a tms"><div class=tm>{crest(h, 190, '#fff')}<span>{esc(TR(s.get("home_ad", h)))}</span></div><div class=tm>{crest(a, 190, '#fff')}<span>{esc(TR(s.get("away_ad", a)))}</span></div></div>
{f'<div class="a gb"><span class=l>GOLLER</span>{chips}</div>' if goals else ''}
{f'<div class="a nt">{esc(s["text"])}</div>' if s.get('text') else ''}{foot(s)}"""
    return page(body, css, "#050c22")


# ---------------------------------------------------------------- flas
def flas(s):
    if s.get("foto"):
        return flas_foto(s)
    rows = "".join(f'<div class=r><small>{esc(k)}</small><b>{esc(v)}</b></div>' for k, v in s.get("info", []))
    extra = s.get("extra")  # alt şerit: ikinci olay
    css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ghost{{right:-80px;top:180px;font-family:Anton;font-size:900px;line-height:.8;color:rgba(255,255,255,.045);letter-spacing:-.04em}}
.flash{{left:64px;top:196px;display:flex;align-items:center;gap:16px}}
.flash b{{background:#E5203A;color:#fff;font-weight:800;font-size:24px;letter-spacing:.2em;padding:8px 16px}}
.flash span{{color:{GREEN};font-weight:800;font-size:24px;letter-spacing:.24em}}
.ttl{{left:56px;top:262px;font-size:150px;line-height:1;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.5)}}
.num{{left:40px;top:430px;font-family:Anton;font-size:640px;line-height:.82;letter-spacing:-.04em;
 background:linear-gradient(176deg,#fff 0,#e6ecf8 40%,#8ea2c8 54%,#fff 66%,#c7d1e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(14px 20px 0 rgba(5,12,34,.9))}}
.unit{{left:64px;top:980px;display:flex;align-items:center;gap:22px}}
.unit span{{font-family:Anton;font-size:96px;line-height:1;color:{GREEN};white-space:nowrap}}
.unit i{{flex:none;width:120px;height:10px;background:{GREEN}}}
.line{{left:64px;right:64px;top:1112px;color:#fff;font-size:44px;line-height:1.22;font-weight:700}}
.pan{{left:64px;right:64px;top:1330px;display:grid;grid-template-columns:1fr 1fr;background:rgba(6,14,40,.84);border-top:6px solid {GREEN}}}
.pan .r{{padding:24px 26px;border-right:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12)}}
.pan .r:nth-child(2n){{border-right:0}}
.pan small{{display:block;font-weight:800;font-size:18px;letter-spacing:.22em;color:{GREEN};margin-bottom:10px}}
.pan b{{display:block;color:#fff;font-size:32px;font-weight:800;white-space:nowrap}}
.ex{{left:64px;right:64px;top:1640px;background:#fff;color:{INK};padding:22px 26px;font-size:30px;font-weight:800;clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%)}}
.ex small{{display:block;font-size:17px;letter-spacing:.2em;color:{NAVY};margin-bottom:6px}}
"""
    body = f"""<div class="a bg"></div>{foto(s)}<div class="a ghost nw">{esc(s.get('ghost', ''))}</div>{FRONT}{head(s)}
<div class="a flash nw"><b>{esc(s.get('flash', 'SON DAKİKA'))}</b><span>{esc(s.get('kicker', ''))}</span></div>
<div class="a ttl one">{esc(s['title'])}</div>
<div class="a num nw">{esc(s['number'])}</div>
<div class="a unit"><i></i><span class=one>{esc(s['unit'])}</span></div>
<div class="a line">{esc(s['line'])}</div>
<div class="a pan">{rows}</div>
{f'<div class="a ex"><small>{esc(extra[0])}</small>{esc(extra[1])}</div>' if extra else ''}{foot(s)}"""
    return page(body, css, "#081a44")


def flas_foto(s):
    """FOTOĞRAFLI SON DAKİKA (Buğra, 20 Ara: "böyle durumlarda artık hep görsel atalım"): olay fotoğrafı (nakavt anı,
    kazananın sevinci, gol anı) üst yarıda renkli ve net; rakam küçülür, birimle yan yana. spec "foto_konum" (CSS
    background-position, vars. "center 30%") fotoğrafın öznesini kadraja alır."""
    rows = "".join(f'<div class=r><small>{esc(k)}</small><b>{esc(v)}</b></div>' for k, v in s.get("info", []))
    extra = s.get("extra")
    u = V.uri(V.R / "brand" / "foto" / s["foto"])
    css = f"""
.bg{{inset:0;background:#081a44}}
.ph{{left:0;top:330px;width:{W}px;height:980px;background:url({u}) {s.get('foto_konum', 'center 30%')}/cover;filter:saturate(.9) contrast(1.06)}}
.phg{{left:0;top:328px;width:{W}px;height:984px;background:linear-gradient(180deg,#081a44 0,rgba(8,26,68,0) 16%,rgba(8,26,68,0) 50%,rgba(8,26,68,.6) 78%,#081a44 100%)}}
.flash{{left:64px;top:196px;display:flex;align-items:center;gap:16px}}
.flash b{{background:#E5203A;color:#fff;font-weight:800;font-size:24px;letter-spacing:.2em;padding:8px 16px}}
.flash span{{color:{GREEN};font-weight:800;font-size:24px;letter-spacing:.24em;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.ttl{{left:56px;top:262px;font-size:150px;line-height:1;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.nr{{left:60px;top:880px;display:flex;align-items:flex-end;gap:26px}}
.nr .n{{font-family:Anton;font-size:250px;line-height:.82;letter-spacing:-.03em;
 background:linear-gradient(176deg,#fff 0,#e6ecf8 40%,#8ea2c8 54%,#fff 66%,#c7d1e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(8px 12px 0 rgba(5,12,34,.9))}}
.nr .u{{display:flex;align-items:center;gap:18px;padding-bottom:10px}}.nr .u i{{width:80px;height:8px;background:{GREEN}}}
.nr .u span{{font-family:Anton;font-size:84px;line-height:1;color:{GREEN};white-space:nowrap}}
.line{{left:64px;right:64px;top:1130px;color:#fff;font-size:44px;line-height:1.22;font-weight:700}}
.pan{{left:64px;right:64px;top:1330px;display:grid;grid-template-columns:1fr 1fr;background:rgba(6,14,40,.84);border-top:6px solid {GREEN}}}
.pan .r{{padding:24px 26px;border-right:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12)}}
.pan .r:nth-child(2n){{border-right:0}}
.pan small{{display:block;font-weight:800;font-size:18px;letter-spacing:.22em;color:{GREEN};margin-bottom:10px}}
.pan b{{display:block;color:#fff;font-size:32px;font-weight:800;white-space:nowrap}}
.ex{{left:64px;right:64px;top:1640px;background:#fff;color:{INK};padding:22px 26px;font-size:30px;font-weight:800;clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%)}}
.ex small{{display:block;font-size:17px;letter-spacing:.2em;color:{NAVY};margin-bottom:6px}}
"""
    body = f"""<div class="a bg"></div><div class="a ph"></div><div class="a phg"></div>{FRONT}{head(s)}
<div class="a flash nw"><b>{esc(s.get('flash', 'SON DAKİKA'))}</b><span>{esc(s.get('kicker', ''))}</span></div>
<div class="a ttl one">{esc(s['title'])}</div>
<div class="a nr"><span class="n nw">{esc(s['number'])}</span><span class=u><i></i><span>{esc(s['unit'])}</span></span></div>
<div class="a line">{esc(s['line'])}</div>
<div class="a pan">{rows}</div>
{f'<div class="a ex"><small>{esc(extra[0])}</small>{esc(extra[1])}</div>' if extra else ''}{foot(s)}"""
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- macOnu
def _dk(m):
    """"90+3" → 93 (eksen konumu için)."""
    a, _, b = str(m).partition("+"); return int(a) + (int(b) if b else 0)


def akis(s):
    """MAÇ AKIŞI v2 (Buğra, 18 Ara: "yeşil çizgi olmadan, daha belirgin; fonksiyonel ve görsel en iyi hali").
    s["events"] = [[dakika, "h"|"a", oyuncu], ...]  (dakika "90+3" olabilir).
    - Zaman ekseni 0–90(+): ev sahibi golleri eksenin ÜSTÜNDE, deplasman golleri ALTINDA; her gol takım logolu rozet + dakika.
    - Eksende gol anındaki skor (1-0, 1-1 …) → skorun nasıl ilerlediği tek bakışta okunur.
    - 45'te devre çizgisi; başlıkta İY ve MS skoru.
    - Altta iki sütun: takım başına golcüler (tam ad + dakika), takımın kendi tarafında.
    - Yakın dakikalı goller çakışmasın diye rozetler ikinci kademeye kayar."""
    # TAM ÖZET (Buğra, 18 Ara): kartlar ve oyuncu değişiklikleri de gösterilir.
    # events öğesi: [dk, "h"|"a", oyuncu, tür]; tür yoksa "gol". tür: "gol" | "pen" (penaltı golü) | "kk" (kendi kalesine) | "sari" | "kirmizi" | "ikisari"
    #   | "degisiklik" (oyuncu = "Giren > Çıkan").
    tum = sorted(s["events"], key=lambda e: _dk(e[0]))
    tur = lambda e: e[3] if len(e) > 3 else "gol"
    ev = [e for e in tum if tur(e) in ("gol", "pen", "kk")]
    kart = [e for e in tum if tur(e) in ("sari", "kirmizi", "ikisari")]
    deg = [e for e in tum if tur(e) == "degisiklik"]
    h, a = s["home"], s["away"]
    hn, an = s.get("home_ad", h), s.get("away_ad", a)
    hc, ac = takim_renkleri(s)
    end = max(93, max(_dk(e[0]) for e in tum) + 3)
    W = 100   # yüzde: eksen panel genişliğini doldurur
    X = lambda m: W * _dk(m) / end
    # 1) skor ilerleyişi + İY
    hg = ag = 0; ih = ia = 0; seq = []
    for e in ev:
        if e[1] == "h": hg += 1
        else: ag += 1
        if _dk(e[0]) <= 45 or str(e[0]).startswith("45+"): ih, ia = hg, ag
        seq.append((e, X(e[0]), f"{hg}-{ag}"))
    # 2) rozet yerleşimi: her taraf tek sıra; yakın goller yana açılır (min %11.5), eğik bağlantı çizgisiyle gol anına bağlanır
    GAP, LO, HI = 11.5, 5.5, 94.5
    pos = {}
    for side in ("h", "a"):
        xs = [(i, x) for i, (e, x, _) in enumerate(seq) if e[1] == side]
        cx = []
        for _, x in xs: cx.append(max(x, LO, (cx[-1] + GAP) if cx else -99))
        over = (cx[-1] - HI) if cx else 0
        if over > 0:                      # sağa taşarsa kümeyi geri kaydır
            cx[-1] -= over
            for k in range(len(cx) - 2, -1, -1): cx[k] = min(cx[k], cx[k + 1] - GAP)
        for (i, _), c in zip(xs, cx): pos[i] = c
    marks = lines = ""
    for i, (e, x, sc) in enumerate(seq):
        team = h if e[1] == "h" else a
        col = hc if e[1] == "h" else ac
        c = pos[i]
        y1, y2 = (116, 84) if e[1] == "h" else (122, 154)
        lines += f'<line x1="{x:.2f}%" y1="{y1}" x2="{c:.2f}%" y2="{y2}" stroke="rgba(255,255,255,.8)" stroke-width="3"/>'
        lines += f'<circle cx="{x:.2f}%" cy="119" r="9" fill="#fff" stroke="{col}" stroke-width="5"/>'
        marks += (f'<div class="gm {e[1]}" style="left:{c:.2f}%"><span class=ch style="border-color:{col}">{crest(team, 40)}<b>{esc(str(e[0]))}\'{" P" if tur(e) == "pen" else " KK" if tur(e) == "kk" else ""}</b></span></div>')
    # kart ve değişiklik işaretleri: eksenin hemen yanında küçük simgeler (ev üstte, deplasman altta)
    for e in kart:
        x = X(e[0]); k = "y" if tur(e) == "sari" else "r"
        extra = '<i class="kt y ust"></i>' if tur(e) == "ikisari" else ""
        marks += f'<div class="km {e[1]}" style="left:{x:.2f}%">{extra}<i class="kt {k}"></i></div>'
    for e in deg:
        marks += f'<div class="dm {e[1]}" style="left:{X(e[0]):.2f}%">⇄</div>'
    # 3) skor rozetleri: birbirine çok yakınsa yalnız kümedeki son skor gösterilir
    shown = []
    for e, x, sc in seq:
        if shown and x - shown[-1][0] < 7.5: shown[-1] = (x, sc, e[1])
        else: shown.append((x, sc, e[1]))
    for x, sc, sd in shown:
        marks += f'<div class="sc {sd}" style="left:{x:.2f}%;border-color:{hc if sd == "h" else ac}">{sc}</div>'
    marks = f'<svg class=lk width="100%" height="240">{lines}</svg>' + marks
    ticks = "".join(f'<i class=tk style="left:{W * m / end:.2f}%"></i>' + (f'<em class=tl style="left:{W * m / end:.2f}%">{m}\'</em>' if m in (0, 90) else '')
                    for m in (0, 15, 30, 60, 75, 90))
    ht = f'<i class=ht style="left:{W * 45 / end:.2f}%"></i><em class="tl hl" style="left:{W * 45 / end:.2f}%">İY</em>'
    def col_(side, team, nm):
        g = []
        for e in ev:
            if e[1] != side: continue
            if g and g[-1][0] == e[2]: g[-1][1].append(e[0])
            else: g.append((e[2], [e[0]]))
        li = "".join(f'<div class=sr><b>{esc(n)}</b><span>{", ".join(esc(str(m)) + "\'" for m in ms)}</span></div>' for n, ms in g) or '<div class="sr bos">—</div>'
        kk = "".join(f'<div class=mr><i class="kt {"y" if tur(e) == "sari" else "r"}"></i><b>{esc(e[2])}</b><span>{esc(str(e[0]))}\'</span></div>'
                     for e in kart if e[1] == side)
        dd = ""
        for e in deg:
            if e[1] != side: continue
            gi, _, ci = str(e[2]).partition(">")
            dd += f'<div class="mr dg"><span class=dk>{esc(str(e[0]))}\'</span><em class=up>▲</em><b>{esc(gi.strip())}</b><em class=dn>▼</em><b class=ck>{esc(ci.strip())}</b></div>'
        return f'<div class="sl s-{side}"><div class=sh>{crest(team, 34)}<span>{esc(TR(nm))}</span></div></div>'
    # DAKİKA SIRASI (Buğra, 19 Ara: "dakika sırasına göre satırlar aşağı doğru gitse… 2 ve 50. dakikalar aynı satırda olmasa"):
    # her olay (gol, kart, değişiklik) kendi satırında, yukarıdan aşağı dakika sırasıyla; ev sahibi solda, deplasman sağda.
    def hucre(e):
        t = tur(e); dk = esc(str(e[0])) + "'"
        if t in ("gol", "pen", "kk"):
            ek = " (P)" if t == "pen" else " (KK)" if t == "kk" else ""
            return f'<div class=sr><b>{esc(e[2])}{ek}</b><span>{dk}</span></div>'
        if t == "degisiklik":
            gi, _, ci = str(e[2]).partition(">")
            return f'<div class="mr dg"><span class=dk>{dk}</span><em class=up>▲</em><b>{esc(gi.strip())}</b><em class=dn>▼</em><b class=ck>{esc(ci.strip())}</b></div>'
        ek = '<i class="kt y"></i>' if t == "ikisari" else ""
        return f'<div class=mr>{ek}<i class="kt {"y" if t == "sari" else "r"}"></i><b>{esc(e[2])}</b><span>{dk}</span></div>'
    def sira():
        if not tum: return ""
        sat = "".join(f'<div class=er><div class="sl s-h">{hucre(e) if e[1] == "h" else ""}</div><div class="sl s-a">{hucre(e) if e[1] == "a" else ""}</div></div>' for e in tum)
        return f'<div class="olay{" sik" if len(tum) > 9 else ""}">{sat}</div>'
    return (f'<div class="a akis"><div class=hd2><span class=lb>{esc(s.get("akis_label", "MAÇIN AKIŞI"))}</span>'
            f'<span class=ims>{esc(s.get("skor_ozet") or f"İY {ih}-{ia} · MS {hg}-{ag}")}</span></div>'  # 24 Ara: uzatma/penaltı için skor_ozet
            f'<div class=trk><div class=ln></div>{ticks}{ht}{marks}</div>'
            f'<div class=cols>{col_("h", h, hn)}{col_("a", a, an)}</div>{sira()}</div>')


AKIS_CSS = f"""
.akis{{left:64px;right:64px;top:1222px;padding:22px 36px 18px;background:linear-gradient(180deg,rgba(6,14,40,.93),rgba(6,14,40,.84));border-top:6px solid {GREEN};
 box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.akis .hd2{{display:flex;justify-content:space-between;align-items:baseline}}
.akis .lb{{font-weight:800;font-size:19px;letter-spacing:.24em;color:{GREEN}}}
.akis .ims{{font-family:'IBM Plex Mono';font-weight:600;font-size:21px;letter-spacing:.06em;color:rgba(255,255,255,.75)}}
.trk{{position:relative;height:222px;margin:0 34px}}
.trk .ln{{position:absolute;left:0;right:0;top:116px;height:6px;border-radius:3px;background:rgba(255,255,255,.28)}}
.trk .tk{{position:absolute;top:110px;width:2px;height:18px;margin-left:-1px;background:rgba(255,255,255,.45)}}
.trk .ht{{position:absolute;top:18px;height:200px;margin-left:-1px;border-left:2px dashed rgba(255,255,255,.35)}}
.trk .tl{{position:absolute;top:126px;transform:translateX(-50%);font-style:normal;font-family:'IBM Plex Mono';font-size:15px;color:rgba(255,255,255,.5)}}
.trk .tl.hl{{top:0;font-weight:700;color:rgba(255,255,255,.7);font-family:Inter,sans-serif;letter-spacing:.12em}}
.trk .lk{{position:absolute;left:0;top:0;overflow:visible}}
.gm{{position:absolute;width:0}}
.gm .ch{{position:absolute;transform:translateX(-50%);display:flex;align-items:center;gap:6px;padding:3px 12px 3px 3px;border-radius:30px;background:#fff;border:4px solid;white-space:nowrap;box-shadow:0 8px 18px rgba(0,0,0,.35)}}
.gm .ch b{{font-family:'IBM Plex Mono';font-weight:700;font-size:25px;color:{INK}}}
.gm.h .ch{{top:28px}}.gm.a .ch{{top:152px}}
.trk .sc{{position:absolute;top:104px;transform:translateX(-50%);min-width:44px;padding:1px 6px;border-radius:14px;background:#0b1530;border:3px solid;
 font-family:'IBM Plex Mono';font-weight:700;font-size:17px;color:#fff;text-align:center;z-index:3;white-space:nowrap}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:4px;padding-top:12px;border-top:1px solid rgba(255,255,255,.14)}}
.sl .sh{{display:flex;align-items:center;gap:12px;margin-bottom:4px}}
/* FERAH LİSTE (Buğra, 20 Ara: "takımın altında golleri yazıyoruz… takım adıyla biraz daha boşluk… sayfanın altını da kullanabiliriz") */
.cols{{padding-bottom:14px}}.olay{{margin-top:6px}}.olay .er{{padding:4px 0}}
.sl .sh img{{background:#fff;border-radius:50%;padding:4px;box-sizing:content-box;object-fit:contain}}
.sl .sh span{{font-weight:800;font-size:19px;letter-spacing:.16em;color:rgba(255,255,255,.7)}}
.sr{{display:flex;justify-content:space-between;gap:10px;font-size:26px;line-height:1.28;color:#fff}}
.sr b{{font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.sr span{{font-family:'IBM Plex Mono';font-weight:700;color:{GREEN};white-space:nowrap}}
.sr.bos{{color:rgba(255,255,255,.4)}}
.kt{{display:inline-block;width:14px;height:20px;border-radius:2px;box-shadow:0 1px 3px rgba(0,0,0,.5)}}.kt.y{{background:#FFD21F}}.kt.r{{background:#E3262E}}
.km{{position:absolute;width:0}}.km .kt{{position:absolute;left:-7px}}.km.h .kt{{top:88px}}.km.a .kt{{top:130px}}.km .kt.ust{{transform:translate(5px,-5px) rotate(12deg)}}
.dm{{position:absolute;transform:translateX(-50%);font-size:20px;font-weight:800;color:#7dffb4;line-height:1}}.dm.h{{top:90px}}.dm.a{{top:128px}}
.ks,.ds{{margin-top:8px;padding-top:8px;border-top:1px dashed rgba(255,255,255,.14)}}
.mr{{display:flex;align-items:center;gap:8px;font-size:21px;line-height:1.4;color:rgba(255,255,255,.9)}}
.mr b{{font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.mr span{{margin-left:auto;font-family:'IBM Plex Mono';font-weight:600;color:rgba(255,255,255,.6)}}
.olay .er{{display:grid;grid-template-columns:1fr 1fr;gap:28px;border-bottom:1px solid rgba(255,255,255,.07)}}.olay .er:last-child{{border-bottom:0}}
.olay.sik .sr{{font-size:22px;line-height:1.25}}.olay.sik .mr{{font-size:18px;line-height:1.3}}
/* SAĞ SÜTUN AYNALI (Buğra, 19 Ara: "sağdaki takımın adı ve logosu sağa yaslı olsa daha iyi olur") — deplasman sütunu sağa yaslı, dakika iç tarafta */
.s-a .sh,.s-a .sr,.s-a .mr{{flex-direction:row-reverse}}.s-a .sr.bos{{text-align:right}}
.s-a .mr span{{margin-left:0;margin-right:auto}}.s-a .mr.dg{{flex-direction:row}}.s-a .mr.dg .dk{{margin-right:auto}}
.mr.dg .dk{{margin-left:0;min-width:44px}}.mr.dg em{{font-style:normal;font-size:14px}}.mr.dg .up{{color:{GREEN}}}.mr.dg .dn{{color:#ff6b6b}}.mr.dg .ck{{color:rgba(255,255,255,.55);font-weight:600}}
"""



# TAKIM RENKLERİ (Buğra, 18 Ara): maç hikâyesindeki çapraz iki renk takımların ana renkleri olur.
# config/takim-renkleri.json → [ana, ikinci]. Benzer renkli iki takımda deplasman ikinci rengini alır. Spec'te home_color/away_color öncelikli.
import json as _json, pathlib as _pl
_RENK = {k: v for k, v in _json.load(open(_pl.Path(__file__).resolve().parents[2] / "config" / "takim-renkleri.json")).items() if not k.startswith("_")}
def _rgb(x): x = x.lstrip("#"); return tuple(int(x[i:i + 2], 16) for i in (0, 2, 4))
def _rgba(x, al):
    r, g, b = _rgb(x)
    if (0.299 * r + 0.587 * g + 0.114 * b) / 255 > .5:   # açık renk (sarı, beyaz…): beyaz yazı okunsun diye koyulaştır
        r, g, b = (int(v * .85) for v in (r, g, b)); al = min(al, .5)
    return f"rgba({r},{g},{b},{al})"
def _yakin(a, b): return sum((p - q) ** 2 for p, q in zip(_rgb(a), _rgb(b))) ** .5 < 70
def _renk_bul(*adlar):
    for n in adlar:
        if n and n in _RENK: return _RENK[n]
    return None
def takim_renkleri(s):
    h = _renk_bul(s.get("home_ad"), s["home"]); a = _renk_bul(s.get("away_ad"), s["away"])
    if not h: print(f"UYARI: takım rengi yok: {s.get('home_ad', s['home'])} (config/takim-renkleri.json)")
    if not a: print(f"UYARI: takım rengi yok: {s.get('away_ad', s['away'])} (config/takim-renkleri.json)")
    hc = (h or ["#0E1C50"])[0]; ac = (a or ["#6E1228"])[0]
    if a and _yakin(hc, ac): ac = a[1]
    if h and a and _yakin(hc, ac) and len(h) > 1: hc = h[1]
    return (s.get("home_color") or _rgba(hc, .66), s.get("away_color") or _rgba(ac, .66))

def macOnu(s):
    h, a = s["home"], s["away"]
    info = "".join(f'<div><small>{esc(k)}</small><b>{esc(v)}</b></div>' for k, v in s.get("info", []))
    pts = "".join(f'<div class=p>{esc(p)}</div>' for p in s.get("points", []))
    hc, acc = takim_renkleri(s)
    css = f"""
.bg{{inset:0;background:url({sahne_bg(s, 'stad2')}) center top/auto 1920px}}
.L{{inset:0;background:linear-gradient(118deg,{hc} 0 49.8%,transparent 50%)}}
.Rr{{inset:0;background:linear-gradient(118deg,transparent 50.2%,{acc} 50.2%)}}
.C{{inset:0;background:linear-gradient(118deg,transparent 49.4%,{GREEN} 49.5% 50.5%,transparent 50.6%)}}
.gh{{opacity:.2}}
.ttl{{left:64px;top:262px;font-size:112px;color:#fff}}
.vs{{left:0;right:0;top:500px;display:flex;flex-direction:column;align-items:center;gap:60px}}
.tm{{display:flex;align-items:center;gap:28px}}
.tm span{{font-family:Anton;font-size:84px;color:#fff;white-space:nowrap}}
.t{{font-family:Anton;font-size:230px;line-height:.9;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.inf{{left:64px;right:64px;top:1360px;display:grid;grid-template-columns:1fr 1fr;background:rgba(6,14,40,.84);border-top:6px solid {GREEN}}}
.inf div{{padding:22px 26px;border-right:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12)}}
.inf div:nth-child(2n){{border-right:0}}
.inf small{{display:block;font-weight:800;font-size:18px;letter-spacing:.22em;color:{GREEN};margin-bottom:10px}}
.inf b{{display:block;color:#fff;font-size:32px;font-weight:800;white-space:nowrap}}
.pts{{left:64px;right:64px;top:1630px;display:flex;flex-direction:column;gap:12px}}
.pts .p{{background:#fff;color:{INK};font-size:30px;font-weight:800;padding:16px 22px;clip-path:polygon(0 0,100% 0,98.5% 100%,0 100%)}}
"""
    if s.get("events"):   # maç sonucu: bilgi kutuları yerine kronolojik akış; skor bloğu biraz yukarı
        css += AKIS_CSS + ".vs{top:440px!important;gap:30px!important}.inf{display:none}"
        # 20 Ara (Buğra: "sayfanın biraz daha altını da kullanabiliriz"): ferah liste uzayınca kaynak satırı panelin altına iner
        css += ".ft{bottom:14px!important}"
        if len(s["events"]) >= 6:   # 6+ olay (kartlı ya da bol gollü): skor bloğu küçülür, panel yukarı; az olayda normal düzen (22 Ara: arma–panel ve panel–kaynak çakışması)
            css += (".vs{top:420px!important;gap:14px!important}.vs .tm span{font-size:64px!important}.vs .t{font-size:170px!important}"
                    ".vs .tm>*:not(span){transform:scale(.7)}.vs .tm{gap:6px!important}.akis{top:1020px!important}")
        info = ""
    nt = f'<div class="a nt2">{esc(s["note"])}</div>' if s.get("note") else ""
    css += f".nt2{{left:64px;right:64px;top:1748px;color:rgba(255,255,255,.85);font-size:26px;font-weight:700;letter-spacing:.04em}}"
    body = f"""<div class="a bg"></div>{foto(s)}<div class="a L"></div><div class="a Rr"></div><div class="a C"></div>
{'' if s.get("foto") else f'<img class="a gh" src="{CR(h)}" style="left:-260px;top:520px;width:720px"><img class="a gh" src="{CR(a)}" style="right:-260px;top:880px;width:720px">'}
{FRONT}{head(s)}{kick(s)}<div class="a ttl one">{esc(s['title'])}</div>
<div class="a vs"><div class=tm>{crest(h, 200, '#fff')}<span>{esc(TR(s.get("home_ad", h)))}</span></div>
 <span class=t>{esc(s.get('time', ''))}</span>
 <div class=tm><span>{esc(TR(s.get("away_ad", a)))}</span>{crest(a, 200, '#fff')}</div></div>
<div class="a inf">{info}</div><div class="a pts">{pts}</div>{akis(s) if s.get("events") else ""}{nt}{foot(s)}"""
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- liste
def liste(s):
    rows = ""
    for m in s["matches"]:
        sc = m.get("s", "")
        mid = (f'<div class="sc"><span>{esc(sc.split("-")[0])}<em class=e>–</em>{esc(sc.split("-")[1])}</span></div>' if "-" in sc
               else f'<div class="sc tm">{esc(sc or m.get("t", ""))}</div>')
        if m.get("lig"):   # çok ligli liste (Buğra, 19 Ara): saatin/skorun altında lig etiketi
            mid = mid[:-6] + f'<small class=lig>{esc(m["lig"])}</small></div>'
        if m.get("kanal"):   # yayın kanalı (Buğra, 19 Ara: "kanallarını da yaz")
            mid = mid[:-6] + f'<small class=kn>{esc(m["kanal"])}</small></div>'

        g = f'<div class=gl><span>{esc(" · ".join(m.get("hg", [])))}</span><span>{esc(" · ".join(m.get("ag", [])))}</span></div>' if m.get("hg") or m.get("ag") else ""
        rows += (f'<div class=row><div class=sd><i class=cb>{crest(m["h"], 76)}</i><span>{esc(m["h"])}</span></div>{mid}'
                 f'<div class="sd r"><span>{esc(m["a"])}</span><i class=cb>{crest(m["a"], 76)}</i></div>{g}</div>')
    css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ttl{{left:64px;top:262px;font-size:124px;color:#fff}}
.rows{{left:40px;right:40px;top:440px;bottom:165px;display:flex;flex-direction:column;gap:26px}}
.rows .row{{flex:1;max-height:300px}}
.row{{display:grid;grid-template-columns:1fr 210px 1fr;align-items:center;min-height:170px;background:linear-gradient(90deg,rgba(6,16,44,.86),rgba(18,44,104,.78));
 border-left:8px solid {GREEN};clip-path:polygon(0 0,100% 0,98% 100%,0 100%);box-shadow:0 18px 40px rgba(0,0,0,.35)}}
.sd{{display:flex;align-items:center;gap:18px;padding:0 22px;color:#fff;font-size:46px;font-weight:800;letter-spacing:-.005em;white-space:nowrap;min-width:0;text-shadow:0 2px 10px rgba(0,0,0,.45)}}
.cb{{flex:none;width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.4),0 0 0 3px rgba(255,255,255,.18)}}
.cb img{{width:70%!important;height:70%!important;object-fit:contain}}
.sd.r{{justify-content:flex-end}}
.sc{{height:100%;display:flex;align-items:center;justify-content:center;background:{NAVY2};color:#fff;font-family:Anton;font-size:72px}}
.sc{{flex-direction:column}}.sc>span{{white-space:nowrap}}.sc .kn{{font-family:Inter;font-size:19px;font-weight:700;color:#fff;margin-top:3px;white-space:nowrap}}.sc .lig{{font-family:Inter;font-size:17px;font-weight:800;letter-spacing:.12em;color:rgba(255,255,255,.72);margin-top:4px;white-space:nowrap}}.sc em{{color:{GREEN}}}.sc.tm{{font-size:58px;color:{GREEN}}}
.gl{{grid-column:1/-1;display:flex;justify-content:space-between;padding:0 22px 16px;font-family:'IBM Plex Mono';font-size:22px;color:rgba(255,255,255,.75)}}
"""
    if len(s["matches"]) >= 7:   # 24 Ara: 7+ eşleşme (kura listesi) tek hikâyeye sığsın
        css += ".rows .row{min-height:0;max-height:150px;flex:1 1 0}.row .cb{width:78px;height:78px}.row .sd{font-size:38px}.row .sc{font-size:48px}.row .gl{font-size:15px}"
    if len(s["matches"]) <= 2:   # az maç: şeritler büyür, sayfa boş kalmaz
        css += ".rows .row{max-height:520px}.row .sd{font-size:52px;flex-direction:column;justify-content:center;gap:22px}.row .sd.r{flex-direction:column-reverse}.row .cb{width:180px;height:180px}.row .sc{font-size:120px}.row .gl{font-size:28px;padding-bottom:24px}"
    elif len(s["matches"]) <= 4:   # 3–4 maç (Buğra, 19 Ara: "aşırı boşluk var"): şeritler sayfayı doldurur, arma ismin üstünde
        css += (".rows .row{max-height:none;flex:1 1 0}.row .sd{font-size:50px;flex-direction:column;justify-content:center;gap:16px;text-align:center}"
                ".row .sd.r{flex-direction:column-reverse}.row .cb{width:%dpx;height:%dpx}"
                ".row .sc{font-size:96px}.row .sc.tm{font-size:84px}.row .gl{font-size:24px;padding-bottom:18px}") % ((150, 150) if len(s["matches"]) == 3 else (120, 120))
    body = f"""<div class="a bg"></div>{foto(s)}{FRONT}{head(s)}{kick(s)}<div class="a ttl one">{esc(s['title'])}</div><div class="a rows">{rows}</div>{foot(s)}"""
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- arsiv
def arsiv(s):
    css = f"""
.bg{{inset:0;background:url({T['arsiv']}) center/cover}}
.net{{inset:0;background:url({T['filek']}) center/cover;opacity:.05;mix-blend-mode:screen}}
.clip{{left:560px;top:250px;width:470px;transform:rotate(5deg);filter:drop-shadow(0 26px 30px rgba(0,0,0,.55))}}
.tape{{width:160px;height:46px;background:rgba(240,228,190,.72)}}
.yr{{left:46px;top:420px;font-family:Anton;font-size:440px;line-height:.82;letter-spacing:-.03em;background:linear-gradient(180deg,#F4EBD6,#E2D4B2);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(10px 14px 0 rgba(6,40,24,.85)) drop-shadow(0 30px 40px rgba(0,0,0,.5))}}
.ttl{{left:64px;top:262px;font-size:106px;color:{CREAM}}}
.line{{left:64px;right:120px;top:900px;color:{CREAM};font-family:'TeX Gyre Bonum',serif;font-size:56px;line-height:1.14}}
.stamp{{right:80px;top:1250px;width:300px;height:300px;border-radius:50%;border:5px solid rgba(244,235,214,.82);color:rgba(244,235,214,.86);
 display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);text-align:center;box-shadow:inset 0 0 0 15px rgba(244,235,214,.4)}}
.stamp small{{font-weight:800;font-size:19px;letter-spacing:.3em}}.stamp b{{font-family:Anton;font-size:70px;line-height:1;margin:6px 0}}
.date{{left:0;right:0;top:1640px;height:110px;background:{CREAM};color:#0d3a24;display:flex;align-items:center;padding:0 64px}}
.date span{{font-family:Anton;font-size:58px;white-space:nowrap}}
"""
    st = s.get("stamp", ["", "", ""])
    body = f"""<div class="a bg"></div>{foto(s, "yesil")}<img class="a clip" src="{T['kupur']}"><div class="a tape" style="left:720px;top:236px;transform:rotate(-6deg)"></div>
<div class="a net"></div><div class=a style="inset:0;background:radial-gradient(ellipse at 30% 40%,transparent 30%,rgba(3,24,14,.55) 100%)"></div>{FRONT}
{head(s, CREAM, CREAM, CREAM, '#0d3a24')}{kick(s, CREAM)}
<div class="a ttl one">{esc(s['title'])}</div><div class="a yr nw">{esc(s['year'])}</div>
<div class="a line">{esc(s['line'])}</div>
<div class="a stamp"><small>{esc(st[0])}</small><b>{esc(st[1])}</b><small>{esc(st[2])}</small></div>
{f'<img class=a src="{CR(s["crest"])}" style="left:64px;top:1420px;width:150px;height:150px;object-fit:contain;filter:drop-shadow(0 10px 20px rgba(0,0,0,.5))">' if s.get('crest') else ''}
<div class="a date"><span>{esc(s.get('date', ''))}</span></div>{foot(s, CREAM)}"""
    return page(body, css, "#0a3a22")


# ---------------------------------------------------------------- puan (puan durumu)
def puan(s):
    """table: [{"t":takım,"o":oynanan,"g","b","m","av","p"}] sıralı; isteğe bağlı "zone": {"ust":[1,2], "alt":[16,17,18]}"""
    rows = s["table"]; n = len(rows)
    z = s.get("zone", {}); ust = set(z.get("ust", [])); alt = set(z.get("alt", []))
    rh = min(74, (1920 - 470 - 230) // max(n, 1) - 4)
    fs = 30 if n > 14 else 36
    hdr = ('<div class="r h"><span class=n>#</span><span class=tt>TAKIM</span><span>O</span><span>G</span><span>B</span>'
           '<span>M</span><span>AV</span><span class=pp>P</span></div>')
    body_rows = ""
    for i, r in enumerate(rows, 1):
        cls = " u" if i in ust else (" d" if i in alt else "")
        hl = ""   # tarafsız tablo: tek takım vurgusu yok (Buğra, 15 Ara)
        body_rows += (f'<div class="r{cls}{hl}"><span class=n>{i}</span><span class=tt>{crest(r["t"], rh - 22)}<em>{esc(r["t"])}</em></span>'
                      f'<span>{esc(r.get("o",""))}</span><span>{esc(r.get("g",""))}</span><span>{esc(r.get("b",""))}</span>'
                      f'<span>{esc(r.get("m",""))}</span><span>{esc(r.get("av",""))}</span><span class=pp>{esc(r["p"])}</span></div>')
    css = f"""
.bg{{inset:0;background:url({T['yayin']}) center/cover}}
.ttl{{left:64px;top:262px;font-size:112px;color:#fff}}
.tb{{left:40px;right:40px;top:410px;display:flex;flex-direction:column;gap:4px}}
.r{{display:grid;grid-template-columns:72px 1fr 52px 52px 52px 52px 76px 84px;align-items:center;height:{rh}px;
 background:linear-gradient(90deg,rgba(6,16,44,.88),rgba(18,44,104,.80));border-left:8px solid transparent;color:#fff;font-size:{fs}px;font-weight:700}}
.r span{{text-align:center;font-variant-numeric:tabular-nums}}
.r .n{{font-family:Anton;font-size:{fs + 2}px;color:rgba(255,255,255,.8)}}
.r .tt{{display:flex;align-items:center;gap:14px;text-align:left;min-width:0;font-weight:800}}
.r .tt em{{font-style:normal;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.r .pp{{font-family:Anton;font-size:{fs + 6}px;background:{NAVY2};height:100%;display:flex;align-items:center;justify-content:center}}
.r.h{{height:46px;background:none;font-size:18px;font-weight:800;letter-spacing:.18em;color:{GREEN}}}
.r.h .pp,.r.h .n{{background:none;font-family:inherit;font-size:18px;color:{GREEN}}}
.r.u{{border-left-color:{GREEN}}}.r.d{{border-left-color:#E5484D}}
.lg{{left:40px;right:40px;display:flex;gap:34px;font-size:20px;font-weight:700;letter-spacing:.08em;color:rgba(255,255,255,.75)}}
.lg i{{display:inline-block;width:8px;height:22px;margin-right:12px;vertical-align:-4px}}
"""
    zl = s.get("zone_legend", {})   # {"ust": "Şampiyonlar Ligi", "alt": "Küme düşme"} — bölge renginin anlamı
    lg = (f'<div class="a lg" style="top:{410 + 50 + n * (rh + 4) + 26}px">' + "".join(
        f'<span><i style="background:{c}"></i>{esc(zl[k])}</span>' for k, c in (("ust", GREEN), ("alt", "#E5484D")) if zl.get(k)) + "</div>") if zl else ""
    if not any(r.get("g") for r in rows):   # yalnız puan: doğrulanmayan sütun gösterilmez
        css += ".r{grid-template-columns:72px 1fr 120px!important}"
        hdr = '<div class="r h"><span class=n>#</span><span class=tt>TAKIM</span><span class=pp>PUAN</span></div>'
        body_rows = "".join(
            f'<div class="r{" u" if i in ust else (" d" if i in alt else "")}"><span class=n>{i}</span>'
            f'<span class=tt>{crest(r["t"], rh - 22)}<em>{esc(r["t"])}</em></span><span class=pp>{esc(r["p"])}</span></div>'
            for i, r in enumerate(rows, 1))
    body = f"""<div class="a bg"></div>{foto(s, "tablo")}{FRONT}{head(s)}{kick(s)}<div class="a ttl one">{esc(s['title'])}</div>
<div class="a tb">{hdr}{body_rows}</div>{lg}{foot(s)}"""
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- transfer
# TRANSFER (Buğra, 20 Ara: "sezon arasına giriyoruz… transfer söylentisi veya transfer haberi… bir format").
# İki durum: "resmi" (kulüp/KAP açıklaması — yeşil) ve "iddia" (en az iki güçlü kaynak — amber, görselde açık "İDDİA" etiketi).
# spec: {"type":"transfer","durum":"resmi"|"iddia","asama":0-3 (GÖRÜŞME, ANLAŞMA, İMZA, RESMİ),"oyuncu","mevki","yas","ulke",
#        "eski","yeni","bedel","detay":[[etiket,değer]×≤4],"title","iddia_kaynak","source","foto","foto_kaynak","foto_konum"}
AMBER = "#FFB020"
def transfer(s):
    resmi = s.get("durum", "iddia") == "resmi"
    ac = GREEN if resmi else AMBER
    asama = int(s.get("asama", 3 if resmi else 0))
    eski, yeni = s["eski"], s["yeni"]
    hc = (_renk_bul(s.get("eski_ad"), eski) or ["#0E1C50"])[0]
    yc = (_renk_bul(s.get("yeni_ad"), yeni) or ["#6E1228"])[0]
    ph = s.get("foto")
    u = V.uri(V.R / "brand" / "foto" / ph) if ph else ""
    # spec "foto_sol_yumusak":[a,b] → fotoğrafın sol kenarını a→b px arası yumuşakça söndürür (kenardaki istenmeyen kişi/öğe için)
    fs_ = s.get("foto_sol_yumusak")
    alt = "linear-gradient(180deg,#000 58%,transparent 100%)"   # fotoğraf alta doğru söner: kulüp satırının arkasında sert kesik olmaz
    sol = (f"-webkit-mask-image:{alt},linear-gradient(90deg,transparent {fs_[0]}px,#000 {fs_[1]}px);-webkit-mask-composite:source-in" if fs_
           else f"-webkit-mask-image:{alt}")
    css = f"""
.bg{{inset:0;background:url({sahne_bg(s, 'stad2')}) center top/auto 1920px}}
.tint{{inset:0;background:linear-gradient(160deg,{_rgba(hc, .55)} 0,rgba(8,26,68,.9) 45%,{_rgba(yc, .6)} 100%)}}
.ph{{left:0;top:0;width:1080px;height:1320px;background:url({u}) {s.get("foto_konum", "center 20%")}/cover;filter:saturate(.95) contrast(1.05);{sol}}}
.phg{{left:0;top:0;width:1080px;height:1320px;background:linear-gradient(180deg,rgba(8,26,68,.92) 0,rgba(8,26,68,.35) 22%,transparent 34%,transparent 50%,rgba(8,26,68,.7) 70%,rgba(8,26,68,0) 100%)}}
.rozet{{left:64px;top:262px;display:flex;align-items:center;gap:16px}}
.rozet b{{background:{ac};color:{INK};font-weight:900;font-size:30px;letter-spacing:.2em;padding:10px 20px}}
.rozet span{{color:#fff;font-weight:800;font-size:24px;letter-spacing:.22em;opacity:.85}}
.ttl{{left:64px;top:{975 if ph else 340}px;font-size:{80 if ph else 104}px;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.5)}}
.oy{{left:64px;top:{770 if ph else 480}px}}
.oy .ad{{font-family:Anton;font-size:{140 if ph else 170}px;line-height:1;color:#fff;white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.oy .mt{{margin-top:10px;font-family:'IBM Plex Mono';font-weight:700;font-size:28px;letter-spacing:.08em;color:{ac}}}
.yol{{left:64px;right:64px;top:{(1110 if len(s.get('detay', [])) > 2 else 1130) if ph else 760}px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:20px}}
.kl{{display:flex;flex-direction:column;align-items:center;gap:12px}}
.kl small{{font-weight:800;font-size:20px;letter-spacing:.24em;color:rgba(255,255,255,.6)}}
.kl span{{font-family:Anton;font-size:46px;color:#fff;white-space:nowrap}}
.ok{{display:flex;flex-direction:column;align-items:center;gap:10px;min-width:260px}}
.ok i{{display:block;width:240px;height:8px;background:linear-gradient(90deg,rgba(255,255,255,.25),{ac});clip-path:polygon(0 0,94% 0,100% 50%,94% 100%,0 100%)}}
.ok b{{font-family:Anton;font-size:64px;color:{ac};white-space:nowrap}}
.ok em{{font-style:normal;font-weight:800;font-size:18px;letter-spacing:.2em;color:rgba(255,255,255,.65)}}
.as{{left:64px;right:64px;top:{(1420 if len(s.get('detay', [])) > 2 else 1455) if ph else 1150}px;display:grid;grid-template-columns:repeat(4,1fr);gap:0}}
.as div{{position:relative;padding-top:34px;text-align:center;font-weight:800;font-size:20px;letter-spacing:.16em;color:rgba(255,255,255,.4)}}
.as div::before{{content:'';position:absolute;left:0;right:0;top:11px;height:4px;background:rgba(255,255,255,.18)}}
.as div::after{{content:'';position:absolute;left:50%;top:2px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#0b1530;border:4px solid rgba(255,255,255,.3)}}
.as div.on{{color:#fff}}.as div.on::before{{background:{ac}}}.as div.on::after{{background:{ac};border-color:{ac}}}
.as div.su::after{{box-shadow:0 0 0 8px {_rgba(ac, .25)}}}
.dt{{left:64px;right:64px;top:{(1505 if len(s.get('detay', [])) > 2 else 1560) if ph else 1270}px;display:grid;grid-template-columns:repeat({min(max(len(s.get("detay", [])), 1), 2)},1fr);background:rgba(6,14,40,.86);border-top:6px solid {ac}}}
.dt div{{padding:20px 28px;border-right:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12)}}
.dt div:nth-child(2n){{border-right:0}}
.dt small{{display:block;font-weight:800;font-size:20px;letter-spacing:.22em;color:{ac};margin-bottom:8px}}
.dt b{{display:block;color:#fff;font-size:36px;font-weight:800;white-space:nowrap}}
.fk{{right:64px;top:{930 if ph else 1700}px;font-size:15px;font-weight:600;letter-spacing:.04em;color:rgba(255,255,255,.55);white-space:nowrap}}
.ui{{left:64px;right:64px;top:{1672 if ph else 1500}px;display:flex;gap:16px;align-items:flex-start;color:rgba(255,255,255,.88);font-size:22px;line-height:1.3;font-weight:600}}
.ui i{{flex:none;font-style:normal;width:36px;height:36px;border-radius:50%;background:{AMBER};color:{INK};font-weight:900;font-size:24px;display:flex;align-items:center;justify-content:center}}
"""
    adim = ["GÖRÜŞME", "ANLAŞMA", "İMZA", "RESMİ"]
    asm = "".join(f'<div class="{"on" if i <= asama else ""}{" su" if i == asama else ""}">{a}</div>' for i, a in enumerate(adim))
    dt = "".join(f'<div><small>{esc(TR(k))}</small><b>{esc(v)}</b></div>' for k, v in s.get("detay", []))
    mt = " · ".join(esc(TR(x)) for x in (s.get("mevki"), s.get("yas") and f'{s["yas"]} YAŞ', s.get("ulke")) if x)
    ui = ""   # İDDİA notu kaldırıldı (Buğra, 21 Ara): rozet yeterli
    body = f"""<div class="a bg"></div><div class="a tint"></div>{f'<div class="a ph"></div><div class="a phg"></div>' if ph else ''}
{FRONT}{head(s)}{(kick({"kicker": TR(s["kicker"])}, GREEN, 262) if s.get("kicker") else "") if s.get("rozet") is False else f'<div class="a rozet"><b>{"RESMİ" if resmi else "İDDİA"}</b><span>{esc(TR(s.get("kicker", "TRANSFER")))}</span></div>'}
<div class="a oy"><div class=ad>{esc(TR(s["oyuncu"]))}</div><div class=mt>{mt}</div></div>
<div class="a ttl one">{esc(s.get("title", ""))}</div>
<div class="a yol"><div class=kl><small>{"AYRILDIĞI" if resmi else "KULÜBÜ"}</small>{crest(eski, 120, '#fff')}<span>{esc(TR(s.get("eski_ad", eski)))}</span></div>
 <div class=ok><b>{esc(s.get("bedel", ""))}</b><i></i><em>{esc(TR(s.get("bedel_etiket", "" if "BONSERV" in TR(s.get("bedel", "")) else ("BONSERVİS" if resmi else "TEKLİF"))))}</em></div>
 <div class=kl><small>{"YENİ KULÜBÜ" if resmi else "İLGİLENEN"}</small>{crest(yeni, 120, '#fff')}<span>{esc(TR(s.get("yeni_ad", yeni)))}</span></div></div>
<div class="a as">{asm}</div>{f'<div class="a dt">{dt}</div>' if dt else ''}{ui}{f'<div class="a fk">Foto: {esc(s["foto_kaynak"])}</div>' if s.get("foto_kaynak") else ''}{foot({k: v for k, v in s.items() if k != "foto_kaynak"})}"""
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- transferDosya
# TRANSFER DOSYASI 2. sayfa (Buğra, 21 Ara: "piyasa değeri, takım geçmişi, sakatlık geçmişi gibi grafiksel bilgiler…
# oynadığı pozisyonların sahada işaretlenmesi"). Yalnız iki kaynakla doğrulanan veri; doğrulanamayan bölüm spec'ten çıkarılır (boş bölüm çizilmez).
# spec: {"type":"transferDosya","durum","oyuncu","title","kicker",
#        "mevkiler":[[kod, 1=ana|2=alternatif]] (kod: ST, LW, RW, CAM, CM, CDM, LB, RB, CB, GK, LM, RM),
#        "mevki_yazi":[ana, alternatif], "bonservis":[[kulüp, yıl, M€]], "kariyer":[[kulüp, yıl]],
#        "sakatlik":{"bas":"2025-01","son":"2026-12","liste":[[başlangıç "YYYY-AA", bitiş "YYYY-AA", ad, süre]]},
#        "serit":[[etiket, değer]], "source"}
_MEVKI = {"ST": (50, 22), "LW": (17, 34), "RW": (83, 34), "CAM": (50, 52), "LM": (14, 66), "RM": (86, 66), "CM": (50, 76),
          "CDM": (50, 90), "LB": (14, 92), "RB": (86, 92), "CB": (50, 94), "GK": (50, 97)}
def transferDosya(s):
    resmi = s.get("durum", "iddia") == "resmi"
    ac = GREEN if resmi else AMBER
    css = f"""
.bg{{inset:0;background:url({sahne_bg(s, 'stad2')}) center top/auto 1920px}}
.tint{{inset:0;background:linear-gradient(170deg,rgba(8,26,68,.93) 0,rgba(10,22,58,.9) 55%,rgba(30,16,52,.92) 100%)}}
.ttl{{left:64px;top:312px;font-size:92px;color:#fff}}
.sb{{font-weight:800;font-size:20px;letter-spacing:.24em;color:{ac};margin-bottom:18px;white-space:nowrap}}
.sb em{{font-style:normal;color:rgba(255,255,255,.45);margin-left:10px;letter-spacing:.12em}}
.pt{{left:64px;top:440px;width:400px}}
.pitch{{position:relative;width:400px;height:360px;background:linear-gradient(180deg,#1f7a46,#14532f);border:3px solid rgba(255,255,255,.7);overflow:hidden;
  background-image:repeating-linear-gradient(180deg,rgba(255,255,255,.04) 0 48px,transparent 48px 96px),linear-gradient(180deg,#1f7a46,#14532f)}}
.pitch i{{position:absolute;border:3px solid rgba(255,255,255,.7)}}
.pitch .pa{{left:18%;right:18%;top:-3px;height:30%}}.pitch .ga{{left:36%;right:36%;top:-3px;height:11%}}
.pitch .cc{{left:50%;bottom:-70px;width:140px;height:140px;margin-left:-70px;border-radius:50%}}
.pitch .ml{{left:0;right:0;bottom:-3px;height:0;border-width:3px 0 0}}
.pitch .dt{{position:absolute;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-weight:900;font-size:17px;letter-spacing:.02em}}
.pitch .d1{{background:{ac};color:{INK};box-shadow:0 0 0 10px {_rgba(ac, .3)},0 8px 20px rgba(0,0,0,.4);width:72px;height:72px;margin:-36px 0 0 -36px;font-size:20px}}
.pitch .d2{{background:rgba(255,255,255,.92);color:{INK}}}
.lej{{margin-top:18px;display:flex;flex-direction:column;gap:8px;font-size:24px;font-weight:700;color:#fff}}
.lej span{{display:flex;align-items:center;gap:12px;white-space:nowrap}}.lej b{{width:18px;height:18px;border-radius:50%;flex:none}}
.bs{{left:520px;right:64px;top:440px}}
.br{{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;margin-bottom:22px}}
.br .bw{{position:relative;height:64px}}
.br .bw i{{position:absolute;left:0;top:10px;height:44px;background:linear-gradient(90deg,{_rgba(ac, .55)},{ac});border-radius:0 6px 6px 0}}
.br .bw b{{position:absolute;top:4px;font-family:Anton;font-size:46px;color:#fff;white-space:nowrap}}
.br .bw small{{position:absolute;left:0;top:-14px;font-weight:800;font-size:16px;letter-spacing:.14em;color:rgba(255,255,255,.6);white-space:nowrap}}
.ky{{left:64px;right:64px;top:990px}}
.yol{{position:relative;display:flex;justify-content:space-between;padding:0 10px}}
.yol:before{{content:'';position:absolute;left:60px;right:60px;top:52px;height:4px;background:linear-gradient(90deg,rgba(255,255,255,.2),{ac})}}
.yol div{{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;width:150px}}
.yol span{{font-weight:800;font-size:19px;color:#fff;text-align:center;line-height:1.15;white-space:nowrap}}
.yol em{{font-style:normal;font-family:'IBM Plex Mono';font-weight:700;font-size:22px;color:{ac}}}
.yol div.son span{{color:{ac}}}
.sk{{left:64px;right:64px;top:1270px}}
.tl{{position:relative;height:58px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14)}}
.tl i{{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(135deg,#e5484d 0 10px,#c2373c 10px 20px)}}
.tl u{{position:absolute;top:0;bottom:0;width:1px;background:rgba(255,255,255,.18);text-decoration:none}}
.tla{{position:relative;height:26px;margin-top:8px;font-family:'IBM Plex Mono';font-weight:700;font-size:18px;color:rgba(255,255,255,.55)}}
.skl{{margin-top:18px;display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.skl div{{background:rgba(6,14,40,.8);border-left:6px solid #e5484d;padding:14px 20px}}
.skl small{{display:block;font-family:'IBM Plex Mono';font-weight:700;font-size:18px;color:rgba(255,255,255,.6)}}
.skl b{{display:block;font-size:30px;color:#fff;margin-top:4px;white-space:nowrap}}
.sr{{left:64px;right:64px;top:1590px;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;background:rgba(6,14,40,.86);border-top:6px solid {ac}}}
.sr div{{padding:18px 26px;border-right:1px solid rgba(255,255,255,.12)}}.sr div:last-child{{border-right:0}}
.sr small{{display:block;font-weight:800;font-size:18px;letter-spacing:.22em;color:{ac};margin-bottom:6px}}
.sr b{{display:block;color:#fff;font-size:32px;font-weight:800;white-space:nowrap}}
"""
    body = f'<div class="a bg"></div><div class="a tint"></div>{FRONT}{head(s)}{kick({"kicker": TR(s.get("kicker", "TRANSFER DOSYASI"))}, GREEN, 262)}'
    body += f'<div class="a ttl one">{esc(TR(s.get("title", s["oyuncu"])))}</div>'
    mv = s.get("mevkiler", [])
    if mv:
        dots = "".join(f'<div class="dt d{k}" style="left:{_MEVKI[c][0]}%;top:{_MEVKI[c][1]}%">{esc(c)}</div>' for c, k in mv)
        my = s.get("mevki_yazi", [])
        lej = "".join(f'<span><b style="background:{ac if i == 0 else "#fff"}"></b>{esc(t)}</span>' for i, t in enumerate(my))
        body += (f'<div class="a pt"><div class=sb>SAHADAKİ YERİ</div><div class=pitch><i class=pa></i><i class=ga></i><i class=cc></i><i class=ml></i>{dots}</div>'
                 f'<div class=lej>{lej}</div></div>')
    bv = s.get("bonservis", [])
    if bv:
        mx = max(x[2] for x in bv)
        rows = "".join(f'<div class=br>{crest(k, 64, "#fff")}<div class=bw><small>{esc(y)}</small><i style="width:{max(8, v / mx * 100 * .62):.1f}%"></i>'
                       f'<b style="left:calc({max(8, v / mx * 100 * .62):.1f}% + 16px)">{str(v).replace(".", ",")} M€</b></div></div>' for k, y, v in bv)
        body += f'<div class="a bs"><div class=sb>BONSERVİS GEÇMİŞİ<em>MİLYON €</em></div>{rows}</div>'
    kr = s.get("kariyer", [])
    if kr:
        it = "".join(f'<div class="{"son" if i == len(kr) - 1 else ""}">{crest(k, 100, "#fff")}<em>{esc(y)}</em><span>{esc(TR(n))}</span></div>'
                     for i, (k, y, n) in enumerate(kr))
        body += f'<div class="a ky"><div class=sb>KARİYER YOLU</div><div class=yol>{it}</div></div>'
    sk = s.get("sakatlik")
    if sk:
        def ay(x): y, m = map(int, x.split("-")); return y * 12 + m - 1
        b0, b1 = ay(sk["bas"]), ay(sk["son"]) + 1; n = b1 - b0
        seg = "".join(f'<i style="left:{(ay(a) - b0) / n * 100:.2f}%;width:{(ay(z) + 1 - ay(a)) / n * 100:.2f}%"></i>' for a, z, *_ in sk["liste"])
        yil = "".join(f'<u style="left:{(y * 12 - b0) / n * 100:.2f}%"></u>' for y in range(b0 // 12 + 1, (b1 - 1) // 12 + 1))
        eks = "".join(f'<span style="position:absolute;left:{max(0, (yy * 12 - b0) / n * 100):.2f}%;padding-left:8px">{yy}</span>' for yy in range(b0 // 12, (b1 - 1) // 12 + 1))
        kart = "".join(f'<div><small>{esc(r[4] if len(r) > 4 else "")}</small><b>{esc(r[2])} · {esc(r[3])}</b></div>' for r in sk["liste"])
        body += (f'<div class="a sk"><div class=sb>SAKATLIK GEÇMİŞİ<em>{esc(TR(sk.get("baslik", "")))}</em></div><div class=tl>{yil}{seg}</div>'
                 f'<div class=tla>{eks}</div><div class=skl>{kart}</div></div>')
    sr = s.get("serit", [])
    if sr:
        body += '<div class="a sr">' + "".join(f'<div><small>{esc(TR(k))}</small><b>{esc(v)}</b></div>' for k, v in sr) + '</div>'
    body += foot(s)
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- transferTek
# TRANSFER DOSYASI — TEK HİKÂYE (Buğra, 21 Ara: "tek hikayeye sığdır"): haber + oyuncu profili tek sayfada.
# Fotoğraf sağda (büyütme yok), ad/başlık solda; kulüpler + aşama; altta saha mevkisi, bonservis grafiği, kariyer yolu, sakatlık çizelgesi.
# spec: transfer alanları + transferDosya alanları (mevkiler, mevki_yazi, bonservis, kariyer, sakatlik). Boş bölüm çizilmez.
def transferTek(s):
    bv = s.get("bonservis", [])
    resmi = s.get("durum", "iddia") == "resmi"
    ac = GREEN if resmi else AMBER
    asama = int(s.get("asama", 3 if resmi else 0))
    eski, yeni = s["eski"], s["yeni"]
    ph = s.get("foto")
    u = V.uri(V.R / "brand" / "foto" / ph) if ph else ""
    fs_ = s.get("foto_sol_yumusak", [0, 260])
    mk = (f"-webkit-mask-image:linear-gradient(180deg,#000 60%,transparent 100%),linear-gradient(90deg,transparent {fs_[0]}px,#000 {fs_[1]}px);"
          "-webkit-mask-composite:source-in")
    css = f"""
.bg{{inset:0;background:url({sahne_bg(s, 'stad2')}) center top/auto 1920px}}
.tint{{inset:0;background:linear-gradient(170deg,rgba(8,26,68,.9) 0,rgba(10,22,58,.9) 55%,rgba(30,16,52,.92) 100%)}}
.ph{{right:0;top:0;width:{s.get("foto_gen", 700)}px;height:1000px;background:url({u}) {s.get("foto_konum", "center 0")}/cover;filter:saturate(.95) contrast(1.05);{mk}}}
.phg{{left:0;top:0;width:1080px;height:1000px;background:linear-gradient(180deg,rgba(8,26,68,.85) 0,rgba(8,26,68,.2) 20%,transparent 40%,rgba(8,26,68,.55) 75%,rgba(8,26,68,0) 100%)}}
.oy{{left:64px;top:300px}}
.oy .ad{{font-family:Anton;font-size:132px;line-height:1;color:#fff;white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.oy .mt{{margin-top:12px;font-family:'IBM Plex Mono';font-weight:700;font-size:26px;letter-spacing:.06em;color:{ac};white-space:nowrap}}
.ttl{{left:64px;top:500px;font-size:64px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)}}
.fk{{left:64px;top:584px;font-size:15px;font-weight:600;color:rgba(255,255,255,.5);white-space:nowrap}}
.yl{{left:64px;right:64px;top:640px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:16px;background:rgba(6,14,40,.78);padding:18px 26px;border-top:5px solid {ac}}}
.yl .k{{display:flex;align-items:center;gap:16px}}.yl .k.r{{justify-content:flex-end}}
.yl .k span{{font-family:Anton;font-size:44px;color:#fff;white-space:nowrap}}
.yl .k small{{display:block;font-family:Inter,sans-serif;font-weight:800;font-size:15px;letter-spacing:.22em;color:rgba(255,255,255,.55)}}
.yl .o{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.yl .o i{{display:block;width:150px;height:7px;background:linear-gradient(90deg,rgba(255,255,255,.25),{ac});clip-path:polygon(0 0,94% 0,100% 50%,94% 100%,0 100%)}}
.yl .o b{{font-family:Anton;font-size:40px;color:{ac};white-space:nowrap}}
.yl .o em{{font-style:normal;font-weight:800;font-size:15px;letter-spacing:.16em;color:rgba(255,255,255,.65);white-space:nowrap}}
.as{{left:64px;right:64px;top:806px;display:grid;grid-template-columns:repeat(4,1fr)}}
.as div{{position:relative;padding-top:32px;text-align:center;font-weight:800;font-size:19px;letter-spacing:.14em;color:rgba(255,255,255,.4)}}
.as div::before{{content:'';position:absolute;left:0;right:0;top:10px;height:4px;background:rgba(255,255,255,.18)}}
.as div::after{{content:'';position:absolute;left:50%;top:1px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#0b1530;border:4px solid rgba(255,255,255,.3)}}
.as div.on{{color:#fff}}.as div.on::before{{background:{ac}}}.as div.on::after{{background:{ac};border-color:{ac}}}
.as div.su::after{{box-shadow:0 0 0 8px {_rgba(ac, .25)}}}
.sb{{font-weight:800;font-size:19px;letter-spacing:.24em;color:{ac};margin-bottom:14px;white-space:nowrap}}
.sb em{{font-style:normal;color:rgba(255,255,255,.45);margin-left:10px;letter-spacing:.12em}}
.pt{{left:64px;top:900px;width:330px}}
.pitch{{position:relative;width:330px;height:270px;border:3px solid rgba(255,255,255,.7);overflow:hidden;
  background-image:repeating-linear-gradient(180deg,rgba(255,255,255,.04) 0 40px,transparent 40px 80px),linear-gradient(180deg,#1f7a46,#14532f)}}
.pitch i{{position:absolute;border:3px solid rgba(255,255,255,.7)}}
.pitch .pa{{left:18%;right:18%;top:-3px;height:30%}}.pitch .ga{{left:36%;right:36%;top:-3px;height:11%}}
.pitch .cc{{left:50%;bottom:-55px;width:110px;height:110px;margin-left:-55px;border-radius:50%}}
.pitch .dt{{position:absolute;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:15px}}
.pitch .d1{{background:{ac};color:{INK};box-shadow:0 0 0 9px {_rgba(ac, .3)};width:62px;height:62px;margin:-31px 0 0 -31px;font-size:18px}}
.pitch .d2{{background:rgba(255,255,255,.92);color:{INK}}}
.lej{{margin-top:12px;display:flex;flex-direction:column;gap:6px;font-size:20px;font-weight:700;color:#fff}}
.lej span{{display:flex;align-items:center;gap:10px;white-space:nowrap}}.lej b{{width:15px;height:15px;border-radius:50%;flex:none}}
.bs{{left:450px;right:64px;top:900px}}
.br{{display:grid;grid-template-columns:58px 1fr;gap:14px;align-items:center;margin-bottom:24px}}
.br .bw{{position:relative;height:58px}}
.br .bw i{{position:absolute;left:0;top:12px;height:38px;background:linear-gradient(90deg,{_rgba(ac, .55)},{ac});border-radius:0 6px 6px 0}}
.br .bw b{{position:absolute;top:6px;font-family:Anton;font-size:40px;color:#fff;white-space:nowrap}}
.br .bw small{{position:absolute;left:0;top:-12px;font-weight:800;font-size:15px;letter-spacing:.12em;color:rgba(255,255,255,.6);white-space:nowrap}}
.ky{{left:64px;right:64px;top:{1345 if bv else (1315 if s.get("sakatlik") else 1420)}px}}
.yol{{position:relative;display:grid;padding-top:70px}}
.yol .cz{{position:absolute;top:112px;height:4px;background:linear-gradient(90deg,rgba(255,255,255,.25),{ac})}}
.yol .cz.kes{{background:repeating-linear-gradient(90deg,{ac} 0 12px,transparent 12px 22px)}}
.yol > b{{position:absolute;top:0;transform:translateX(-50%);font-family:Anton;font-size:38px;line-height:1;color:#fff;white-space:nowrap}}
.yol > b.q{{color:{ac}}}
.yol > b::after{{content:'';position:absolute;left:50%;top:46px;margin-left:-8px;border:8px solid transparent;border-top:10px solid {ac};opacity:.9}}
.yol div{{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px}}
.yol span{{font-weight:800;font-size:18px;color:#fff;white-space:nowrap}}
.yol em{{font-style:normal;font-family:'IBM Plex Mono';font-weight:700;font-size:20px;color:{ac}}}
.yol div.son span,.yol div.soru span{{color:{ac}}}
.yol div.soru img{{outline:4px dashed {ac};outline-offset:6px}}
.sk{{left:64px;right:64px;top:1575px}}
.tl{{position:relative;height:44px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14)}}
.tl i{{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(135deg,#e5484d 0 10px,#c2373c 10px 20px)}}
.tl u{{position:absolute;top:0;bottom:0;width:1px;background:rgba(255,255,255,.25)}}
.tl s{{position:absolute;top:50%;transform:translateY(-50%);text-decoration:none;font-weight:800;font-size:19px;color:#fff;white-space:nowrap;padding-left:12px}}
.sk.sag{{left:450px;top:900px}}
.pt.orta{{left:64px;right:64px;width:auto;top:950px;display:flex;flex-direction:column;align-items:center}}
.pt.orta .sb{{margin-bottom:14px}}.pt.orta .pitch{{width:460px;height:290px}}
.pt.orta .lej{{flex-direction:row;gap:34px;margin-top:16px}}
.skr{{left:64px;right:64px;top:1622px}}
.pt.yan{{left:64px;top:950px;width:440px}}.pt.yan .pitch{{width:440px;height:300px}}.pt.yan .lej{{margin-top:14px}}
.kn{{left:540px;right:64px;top:950px}}
.kk{{background:rgba(6,14,40,.82);border-top:5px solid {ac}}}
.kk div{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:11px 22px;border-bottom:1px solid rgba(255,255,255,.1)}}
.kk div:last-child{{border-bottom:0}}
.kk small{{font-weight:800;font-size:16px;letter-spacing:.2em;color:rgba(255,255,255,.55);white-space:nowrap}}
.kk b{{font-size:28px;font-weight:800;color:#fff;white-space:nowrap}}
.skg{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.skg div{{background:rgba(6,14,40,.82);border-left:6px solid #e5484d;padding:12px 20px}}
.skg small{{display:block;font-family:'IBM Plex Mono';font-weight:700;font-size:17px;color:rgba(255,255,255,.6)}}
.skg b{{display:block;font-size:30px;color:#fff;margin-top:2px;white-space:nowrap}}
.skl{{margin-top:16px;display:flex;flex-direction:column;gap:12px}}
.skl div{{background:rgba(6,14,40,.8);border-left:6px solid #e5484d;padding:12px 18px}}
.skl small{{display:block;font-family:'IBM Plex Mono';font-weight:700;font-size:17px;color:rgba(255,255,255,.6)}}
.skl b{{display:block;font-size:30px;color:#fff;margin-top:2px;white-space:nowrap}}
.tla{{position:relative;height:24px;margin-top:6px;font-family:'IBM Plex Mono';font-weight:700;font-size:17px;color:rgba(255,255,255,.55)}}
"""
    def lg(t, n): return crest(t, n, "#fff")
    adim = ["GÖRÜŞME", "ANLAŞMA", "İMZA", "RESMİ"]
    asm = "".join(f'<div class="{"on" if i <= asama else ""}{" su" if i == asama else ""}">{a}</div>' for i, a in enumerate(adim))
    mt = " · ".join(esc(TR(x)) for x in (s.get("mevki"), s.get("yas") and f'{s["yas"]} YAŞ', s.get("ulke"), s.get("mt_ek")) if x)
    body = f"""<div class="a bg"></div><div class="a tint"></div>{f'<div class="a ph"></div>' if ph else ''}<div class="a phg"></div>
{FRONT}{head(s)}<div class="a oy"><div class=ad>{esc(TR(s["oyuncu"]))}</div><div class=mt>{mt}</div></div>
<div class="a ttl one">{esc(s.get("title", ""))}</div>{f'<div class="a fk">Foto: {esc(s["foto_kaynak"])}</div>' if s.get("foto_kaynak") else ''}
<div class="a yl"><div class=k>{lg(eski, 84)}<span><small>{"AYRILDIĞI" if resmi else "KULÜBÜ"}</small>{esc(TR(s.get("eski_ad", eski)))}</span></div>
 <div class=o>{f'<b>{esc(s["bedel"])}</b>' if s.get("bedel") else ''}<i></i><em>{esc(TR(s.get("bedel_etiket", "BONSERVİS" if resmi else "TEKLİF")))}</em></div>
 <div class="k r"><span style="text-align:right"><small>{"YENİ KULÜBÜ" if resmi else "İLGİLENEN"}</small>{esc(TR(s.get("yeni_ad", yeni)))}</span>{lg(yeni, 84)}</div></div>
<div class="a as">{asm}</div>"""
    mv = s.get("mevkiler", [])
    if mv:
        dots = "".join(f'<div class="dt d{k}" style="left:{_MEVKI[c][0]}%;top:{_MEVKI[c][1]}%">{esc(c)}</div>' for c, k in mv)
        lej = "".join(f'<span><b style="background:{ac if i == 0 else "#fff"}"></b>{esc(t)}</span>' for i, t in enumerate(s.get("mevki_yazi", [])))
        if bv:
            body += f'<div class="a pt"><div class=sb>SAHADAKİ YERİ</div><div class=pitch><i class=pa></i><i class=ga></i><i class=cc></i>{dots}</div><div class=lej>{lej}</div></div>'
        else:
            kn = s.get("kunye", [])
            if kn:   # KİŞİSEL BİLGİ KARTI sahanın yanında (Buğra, 21 Ara: "sahanın yanında kişisel bilgi kartı olsun")
                body += f'<div class="a pt yan"><div class=sb>MEVKİ</div><div class=pitch><i class=pa></i><i class=ga></i><i class=cc></i>{dots}</div><div class=lej>{lej}</div></div>'
                rows = "".join(f'<div><small>{esc(TR(k))}</small><b>{esc(v)}</b></div>' for k, v in kn)
                body += f'<div class="a kn"><div class=sb>KİŞİSEL BİLGİLER</div><div class=kk>{rows}</div></div>'
            else:
                body += f'<div class="a pt orta"><div class=sb>MEVKİ</div><div class=pitch><i class=pa></i><i class=ga></i><i class=cc></i>{dots}</div><div class=lej>{lej}</div></div>'
    bv = s.get("bonservis", [])
    if bv:
        mx = max(x[2] for x in bv)
        rows = "".join(f'<div class=br>{lg(k, 58)}<div class=bw><small>{esc(y)}</small><i style="width:{max(8, v / mx * 62):.1f}%"></i>'
                       f'<b style="left:calc({max(8, v / mx * 62):.1f}% + 14px)">{str(v).replace(".", ",")} M€</b></div></div>' for k, y, v in bv)
        body += f'<div class="a bs"><div class=sb>BONSERVİS GEÇMİŞİ<em>MİLYON €</em></div>{rows}</div>'
    kr = s.get("kariyer", [])
    if kr:
        # KARİYER YOLU (Buğra, 21 Ara): bonservis rakamı iki kulüp arasındaki geçiş çizgisinin üstünde; en sağda gideceği kulüp "?" ile.
        # kariyer: [[kulüp, yıl, ad, bu kulübe geçiş bedeli]] — son öğede yıl/bedel "?" verilebilir; "soru": true ise soru işaretli gösterilir
        n = len(kr)
        it, fee = "", ""
        for i, r in enumerate(kr):
            soru = len(r) > 4 and r[4]
            it += (f'<div class="{"soru" if soru else ("son" if i == n - 1 else "")}">{lg(r[0], 84)}<em>{esc(r[1])}</em>'
                   f'<span>{esc(TR(r[2]))}{"?" if soru else ""}</span></div>')
            if i and len(r) > 3 and r[3]:
                fee += f'<b class="{"q" if soru else ""}" style="left:{i / n * 100:.3f}%">{esc(r[3])}</b>'
        sq = n - 1 if len(kr[-1]) > 4 and kr[-1][4] else n
        body += (f'<div class="a ky"><div class=sb>KARİYER YOLU</div><div class=yol style="grid-template-columns:repeat({n},1fr)">'
                 f'<i class=cz style="left:{50 / n:.3f}%;right:{(n - sq) / n * 100 + 50 / n:.3f}%"></i>'
                 f'{f"""<i class="cz kes" style="left:{(sq - .5) / n * 100:.3f}%;right:{50 / n:.3f}%"></i>""" if sq < n else ""}{fee}{it}</div></div>')
    sk = s.get("sakatlik")
    if sk:
        def ay(x): y, m = map(int, x.split("-")); return y * 12 + m - 1
        b0, b1 = ay(sk["bas"]), ay(sk["son"]) + 1; n = b1 - b0
        seg = "".join(f'<i style="left:{(ay(a) - b0) / n * 100:.2f}%;width:{(ay(z) + 1 - ay(a)) / n * 100:.2f}%"></i>'
                      f'<s style="left:{(ay(z) + 1 - b0) / n * 100:.2f}%">{esc(r[0])} · {esc(r[1])}</s>' for a, z, *r in sk["liste"])
        yil = "".join(f'<u style="left:{(y * 12 - b0) / n * 100:.2f}%"></u>' for y in range(b0 // 12 + 1, (b1 - 1) // 12 + 1))
        eks = "".join(f'<span style="position:absolute;left:{max(0, (yy * 12 - b0) / n * 100):.2f}%;padding-left:8px">{yy}</span>' for yy in range(b0 // 12, (b1 - 1) // 12 + 1))
        if bv:
            body += f'<div class="a sk"><div class=sb>SAKATLIK GEÇMİŞİ<em>{esc(TR(sk.get("baslik", "")))}</em></div><div class=tl>{yil}{seg}</div><div class=tla>{eks}</div></div>'
        else:   # kariyer yolunun altında kartlar
            kart = "".join(f'<div><small>{esc(TR(r[2] if len(r) > 2 else ""))}</small><b>{esc(r[0])} · {esc(r[1])}</b></div>' for a, z, *r in sk["liste"])
            body += f'<div class="a skr"><div class=sb>SAKATLIKLAR<em>{esc(TR(sk.get("baslik", "")))}</em></div><div class=skg>{kart}</div></div>'
        if False:
            seg2 = "".join(f'<i style="left:{(ay(a) - b0) / n * 100:.2f}%;width:{(ay(z) + 1 - ay(a)) / n * 100:.2f}%"></i>' for a, z, *_ in sk["liste"])
            kart = "".join(f'<div><small>{esc(TR(r[2] if len(r) > 2 else ""))}</small><b>{esc(r[0])} · {esc(r[1])}</b></div>' for a, z, *r in sk["liste"])
            body += (f'<div class="a sk sag"><div class=sb>SAKATLIK GEÇMİŞİ<em>{esc(TR(sk.get("baslik", "")))}</em></div><div class=tl>{yil}{seg2}</div>'
                     f'<div class=tla>{eks}</div><div class=skl>{kart}</div></div>')
    body += foot({k: v for k, v in s.items() if k != "foto_kaynak"})
    return page(body, css, "#081a44")


# ---------------------------------------------------------------- ozel (özel gün: yılbaşı/bayram/milli; v4 yayın dili, Buğra 31 Ara: "tasarımı güncelleştir bu eski")
# spec: {"type":"ozel","tema":"yilbasi"|"bayram"|"milli","kicker","ghost" (soluk arka rakam),"number" (dev rakam),"unit","title","line","source"(isteğe bağlı)}
def ozel(s):
    import random
    rnd = random.Random(s.get("seed", 2027))
    tema = s.get("tema", "yilbasi")
    acc2 = "#E5203A" if tema == "milli" else "#F2C230"
    conf = ""
    if tema == "yilbasi":   # ince, seyrek ışık parçacıkları yalnız kenarlarda; yazıya binmez
        for _ in range(38):
            x = rnd.choice([rnd.randint(10, 100), rnd.randint(W - 100, W - 10)]); y = rnd.randint(140, H - 160)
            c = rnd.choice([GREEN, "#fff", acc2])
            sz = rnd.randint(4, 9)
            conf += f'<i class=sp style="left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;background:{c};opacity:{rnd.uniform(.35, .9):.2f};box-shadow:0 0 {sz * 3}px {c}"></i>'
    lights = "".join(f'<i class=lt style="left:{x}%"></i>' for x in (10, 32, 68, 90))
    # YILIN ÖZETİ KOLAJI (Buğra, 31 Ara): arka planda yılın önemli olaylarından fotoğraflar, yarı saydam, yazıyı rahatsız etmeden.
    # spec "kolaj": [{"foto": dosya, "konum": "50% 30%"}…] (en çok 6; 2 sütun × 3 satır), atıf "foto_kaynak" ile alt satırda.
    kol = ""; kol_ust = ""
    if s.get("kolaj"):
        # İÇ İÇE KOLAJ (Buğra, 31 Ara: "boşluk olmasın, birbirine geçmiş olsun, arka taraf full görsellerle kapalı"):
        # 3 sütunlu ızgara; her kare hücresinden ~%45 büyük, hafif eğik, kenarları yumuşak silinir; komşular üst üste biner.
        # Altta bulanık tam ekran fotoğraf boşluk bırakmaz. spec "kolaj": [{"foto","konum"}…]
        import random
        rnd = random.Random(2027)
        ks = s["kolaj"]; cols = 3; rows = (len(ks) + cols - 1) // cols
        cw, ch = W / cols, H / rows; tw, th = cw * 1.5, ch * 1.38
        u0 = V.uri(V.R / "brand" / "foto" / ks[0]["foto"])
        kol = f'<div class=a style="inset:-60px;background:url({u0}) center/cover;filter:blur(30px) brightness(.8)"></div>'
        mh = "linear-gradient(90deg,transparent 0,#000 17%,#000 83%,transparent 100%)"
        mv = "linear-gradient(180deg,transparent 0,#000 15%,#000 85%,transparent 100%)"
        sira = sorted(range(len(ks)), key=lambda k: rnd.random())
        for k in sira:
            it = ks[k]; c, r = k % cols, k // cols
            x = c * cw + cw / 2 - tw / 2 + rnd.uniform(-25, 25); y = r * ch + ch / 2 - th / 2 + rnd.uniform(-25, 25)
            u = V.uri(V.R / "brand" / "foto" / it["foto"])
            kol += (f'<div class=a style="left:{x:.0f}px;top:{y:.0f}px;width:{tw:.0f}px;height:{th:.0f}px;transform:rotate({rnd.uniform(-4, 4):.1f}deg);'
                    f'background:url({u}) {it.get("konum", "center")}/cover;filter:{"grayscale(1) contrast(1.2) brightness(1.05)" if it.get("gri") else "saturate(.8) contrast(1.05)"};'
                    f'-webkit-mask-image:{mh},{mv};-webkit-mask-composite:source-in;mask-image:{mh},{mv};mask-composite:intersect"></div>')
            if it.get("arma"):  # kulüp armasi rozeti (Buğra, 31 Ara: Vlahović Beşiktaşlı görünsün)
                ax, ay = it.get("arma_xy", (x + tw - 260, y + th - 330))
                kol_ust += (f'<div class=a style="left:{ax:.0f}px;top:{ay:.0f}px;width:118px;height:118px;border-radius:50%;background:#fff;'
                            f'box-shadow:0 0 0 4px rgba(255,255,255,.25),0 10px 26px rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center">'
                            f'<img src="{V.uri(V.R / "brand" / "logos" / "hd" / (it["arma"] + ".png"))}" style="width:88px;height:88px;object-fit:contain"></div>')
    has_unit = bool(s.get("unit"))
    y_ttl = 1060 if has_unit else 960
    css = f"""
.bg{{inset:0;background:url({T['stad']}) center/cover;filter:brightness(.5) saturate(.75)}}
.tint{{inset:0;background:radial-gradient(ellipse 75% 40% at 50% 50%,rgba(8,22,60,.88) 0,rgba(8,22,60,.72) 55%,rgba(8,22,60,.5) 100%),linear-gradient(180deg,rgba(6,14,40,.55) 0,rgba(11,31,77,0) 22%,rgba(11,31,77,0) 82%,rgba(6,14,40,.92) 100%)}}
.cr{{left:40px;right:40px;bottom:26px;text-align:center;color:rgba(255,255,255,.38);font-size:12px;line-height:1.35;font-weight:500;white-space:nowrap}}
.lt{{position:absolute;top:-140px;width:280px;height:980px;margin-left:-140px;background:radial-gradient(ellipse at 50% 0,rgba(255,255,255,.32),transparent 70%);filter:blur(10px)}}
.sp{{position:absolute;display:block;border-radius:50%}}
.ghost{{left:0;right:0;top:300px;text-align:center;font-family:Anton;font-size:520px;line-height:.8;color:rgba(255,255,255,.045);letter-spacing:-.02em}}
.kk{{left:0;right:0;top:330px;display:flex;justify-content:center;align-items:center;gap:18px;color:{GREEN};font-weight:800;font-size:28px;letter-spacing:.3em}}
.kk b{{width:64px;height:4px;background:{GREEN}}}
.num{{left:0;right:0;top:420px;text-align:center;font-family:Anton;font-size:480px;line-height:.86;letter-spacing:-.02em;
 background:linear-gradient(176deg,#fff 0,#e6ecf8 40%,#8ea2c8 54%,#fff 66%,#c7d1e6 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(12px 18px 0 rgba(5,12,34,.9))}}
.unit{{left:0;right:0;top:880px;display:flex;justify-content:center;align-items:center;gap:22px}}
.unit span{{font-family:Anton;font-size:84px;line-height:1;color:{GREEN};white-space:nowrap}}
.unit i{{flex:none;width:90px;height:8px;background:{GREEN}}}
.ot{{left:0;right:0;top:{y_ttl}px;text-align:center;font-family:Anton,Impact,sans-serif;font-size:210px;line-height:1;color:#fff;white-space:nowrap;text-shadow:0 12px 40px rgba(0,0,0,.55)}}
.bar{{left:50%;top:{y_ttl + 250}px;width:160px;height:6px;margin-left:-80px;background:{GREEN}}}
.line{{left:150px;right:150px;top:{y_ttl + 300}px;text-align:center;color:#fff;font-size:46px;line-height:1.3;font-weight:600}}
.sig{{left:0;right:0;top:{y_ttl + 560}px;display:flex;justify-content:center;color:rgba(255,255,255,.7);font-weight:800;font-size:24px;letter-spacing:.34em}}
.hd{{right:auto;height:auto;padding:10px 34px 10px 10px;background:rgba(8,21,47,.82);border-radius:60px;box-shadow:inset 0 0 0 2px {GREEN},0 12px 32px rgba(0,0,0,.5);backdrop-filter:blur(6px)}}
.hd .bb small:empty{{display:none}}
.rz{{left:50%;top:{y_ttl + 530}px;transform:translateX(-50%);display:flex;align-items:center;gap:16px;padding:10px 34px 10px 10px;background:rgba(8,21,47,.82);border-radius:60px;box-shadow:inset 0 0 0 2px {GREEN},0 12px 32px rgba(0,0,0,.5);color:#fff;font-weight:800;font-size:25px;letter-spacing:.15em;white-space:nowrap}}
.rz img{{width:60px;height:60px;border-radius:50%}}
"""
    unit = f'<div class="a unit"><i></i><span class=one>{esc(s["unit"])}</span><i></i></div>' if has_unit else ""
    cr = f'<div class="a cr">Foto: {esc(s["foto_kaynak"])}</div>' if s.get("foto_kaynak") else ""
    kk = f'<div class="a kk nw"><b></b>{esc(s["kicker"])}<b></b></div>' if s.get("kicker") else ""
    body = (f'<div class="a bg"></div>{kol}<div class="a tint"></div>{kol_ust}{"" if kol else lights}{conf}{cr}<div class="a ghost nw">{esc(s.get("ghost", ""))}</div>{FRONT}{"" if s.get("alt_rozet") else head(s)}{kk}'
            f'<div class="a num nw">{esc(s["number"])}</div>{unit}'
            f'<div class="a ot">{esc(s["title"])}</div><div class="a bar"></div>'
            f'<div class="a line">{esc(s.get("line", ""))}</div>'
            + (f'<div class="a rz"><img src="{V.LOGO}"><span>FORKAS ARENA</span></div>' if s.get("alt_rozet") else '<div class="a sig nw">@FORKASARENA</div>'))
    return page(body, css, "#081a44")

def almanak(s):
    """YIL ALMANAĞI (Buğra, 1 Oca 2027): yılın büyük spor etkinlikleri tarih sırasıyla; Türkiye'deki etkinlikler yeşil vurgulu.
    spec: title, sub, rows [{gun:"2", ay:"HAZ", ad:"Konferans Ligi finali", yer:"İstanbul · Beşiktaş Park", tr:true}], kaynak."""
    rows = s["rows"]; n = len(rows)
    top = 380; bot = H - 290; rh = (bot - top) / n
    css = f"""
.bg{{inset:0;background:url({T['stad']}) center/cover;filter:saturate(.7)}}
.tint{{inset:0;background:linear-gradient(180deg,rgba(6,14,40,.9) 0,rgba(8,22,60,.82) 30%,rgba(8,22,60,.9) 70%,rgba(6,14,40,.97) 100%)}}
.kk{{left:0;right:0;top:70px;text-align:center;color:{GREEN};font-weight:800;font-size:30px;letter-spacing:.4em}}
.tt{{left:0;right:0;top:118px;text-align:center;font-family:Anton;font-size:150px;line-height:1;color:#fff;letter-spacing:.01em;text-shadow:0 12px 40px rgba(0,0,0,.6)}}
.sb{{left:0;right:0;top:290px;text-align:center;color:rgba(255,255,255,.78);font-size:34px;font-weight:600}}
.rw{{left:60px;right:60px;height:{rh - 14:.0f}px;display:flex;align-items:center;gap:30px;padding:0 30px 0 0;border-radius:22px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 2px rgba(255,255,255,.08)}}
.rw.tr{{background:linear-gradient(90deg,rgba(34,198,107,.28),rgba(34,198,107,.08));box-shadow:inset 0 0 0 2px rgba(34,198,107,.7)}}
.dt{{width:190px;height:100%;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;border-right:2px solid rgba(255,255,255,.12)}}
.dt.ar b{{font-size:46px!important}}
.dt b{{font-family:Anton;font-size:{min(76, rh * .46):.0f}px;line-height:1;color:#fff;white-space:nowrap}}
.dt small{{font-weight:800;font-size:24px;letter-spacing:.2em;color:{GREEN};margin-top:4px}}
.tx{{flex:1;min-width:0}}
.tx b{{display:block;font-weight:800;font-size:{min(44, rh * .27):.0f}px;color:#fff;line-height:1.1;white-space:nowrap}}
.tx span{{display:block;font-size:{min(30, rh * .2):.0f}px;color:rgba(255,255,255,.72);margin-top:6px;white-space:nowrap}}
.tg{{position:absolute;right:16px;bottom:14px;background:{GREEN};color:{INK};font-weight:800;font-size:16px;letter-spacing:.14em;padding:5px 10px;border-radius:8px}}
.rz{{left:50%;bottom:150px;transform:translateX(-50%);display:flex;align-items:center;gap:16px;padding:10px 34px 10px 10px;background:rgba(8,21,47,.82);border-radius:60px;box-shadow:inset 0 0 0 2px {GREEN},0 12px 32px rgba(0,0,0,.5);color:#fff;font-weight:800;font-size:25px;letter-spacing:.15em;white-space:nowrap}}
.rz img{{width:60px;height:60px;border-radius:50%}}
.src{{left:60px;right:60px;bottom:96px;text-align:center;color:rgba(255,255,255,.5);font-size:20px}}
"""
    body = (f'<div class="a bg"></div><div class="a tint"></div>{FRONT}'
            f'<div class="a kk">{esc(s.get("kicker", "FORKAS ARENA"))}</div><div class="a tt">{esc(s["title"])}</div>'
            f'<div class="a sb">{esc(s.get("sub", ""))}</div>')
    for k, r in enumerate(rows):
        y = top + k * rh
        gz = s.get("goster", n)  # video kareleri için: ilk "goster" satır görünür (Buğra, 1 Oca: almanak video)
        body += (f'<div class="a rw{" tr" if r.get("tr") else ""}" style="top:{y:.0f}px{";opacity:0" if k >= gz else ""}"><div class="dt{" ar" if r.get("aralik") else ""}"><b>{esc(r["gun"])}</b><small>{esc(r["ay"])}</small></div>'
                 f'<div class=tx><b>{esc(r["ad"])}</b><span>{esc(r["yer"])}</span></div>'
                 + ('<div class=tg>TÜRKİYE</div>' if r.get("tr") else "") + '</div>')
    body += f'<div class="a rz"><img src="{V.LOGO}"><span>FORKAS ARENA</span></div>'
    if s.get("kaynak"): body += f'<div class="a src">Kaynak: {esc(s["kaynak"])}</div>'
    return page(body, css, "#081a44")


TURLER = {"sonuc": sonuc, "flas": flas, "macOnu": macOnu, "liste": liste, "arsiv": arsiv, "puan": puan, "transfer": transfer, "transferDosya": transferDosya, "transferTek": transferTek, "ozel": ozel, "almanak": almanak}

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for i, s in enumerate(spec["slides"], 1):
            pg = b.new_page(viewport={"width": W, "height": H}); pg.set_content(TURLER[s["type"]](s)); pg.wait_for_timeout(300)
            pg.evaluate(V.FIT_JS)
            for w in pg.evaluate(V.CHECK_JS): print(f"UYARI {s.get('name', i)}: {w}")
            f = out / f"{s.get('name', f'{i:02d}')}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=92); pg.close(); print(f)
        b.close()
