"""Forkas Arena ızgara köşeleri — Arena Bülten (mavi), Dev Ekran (beyaz), Perde Arkası (yeşil).
Kullanım: python3 pipeline/izgara.py <spec.json> <çıktı_klasörü>
spec: {"kose": "bulten|ekran|perde", "pages": [ {...}, ... ]}  — 1080x1350 JPEG üretir.
Sayfa türleri:
  bulten: cover{date, home, away, score, comp, today}, results{title, groups:[{comp, rows:[[home,score,away]]}]},
          program{title, rows:[[saat, home, away, kanal]]}
  ekran : cover{number, unit, line, comp}
  perde : cover{number, line, footer}, facts{title, kicker, items:[[etiket, metin]]}
Ortak: her sayfada "source" (kaynak satırı).
"""
import base64, json, pathlib, sys, unicodedata, re
from playwright.sync_api import sync_playwright

R = pathlib.Path(__file__).resolve().parent.parent
BL, GR, PA, NV, INK, WH = "#1E3A8A", "#2ECC71", "#EFE6D2", "#0B1D2A", "#2B2B2B", "#FBF8F1"
KOSE = {"bulten": ("ARENA BÜLTEN", "DÜNÜN SONUÇLARI · BUGÜNÜN MAÇLARI"),
        "ekran": ("DEV EKRAN", "GÜNÜN RAKAMI"),
        "perde": ("PERDE ARKASI", "BİLİYOR MUYDUN?")}
COMP_LOGO = {"Süper Lig": "comp/super-lig.svg", "Premier Lig": "comp/premier-league.svg"}

def uri(p):
    p = pathlib.Path(p)
    mt = "image/svg+xml" if p.suffix == ".svg" else "image/png"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()

def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("ı", "i").replace("İ", "I")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

LIB = {p.stem: p for p in (R / "brand/logos/lib").glob("*.png")}
def logo(team):
    k = slug(team)
    for cand in (k, k + "-fk", k + "-fc", k.replace("-fk", "")):
        if cand in LIB:
            return f'<img class=lg src="{uri(LIB[cand])}">'
    for stem, p in LIB.items():
        if stem.startswith(k):
            return f'<img class=lg src="{uri(p)}">'
    print("UYARI eksik logo:", team)
    return f'<span class="lg ph">{team[:3].upper()}</span>'

def comp_logo(c):
    return f'<img class=cl src="{uri(R/"brand/logos"/COMP_LOGO[c])}">' if c in COMP_LOGO else ""

LOGO = uri(R / "brand/logo.svg")
THEME = {  # zemin, ana yazı, başlık gölgesi, vurgu
    "bulten": (BL, PA, GR, GR),
    "ekran": (WH, BL, GR, GR),
    "perde": (GR, BL, PA, BL),
}

def css(kose):
    bg, fg, sh, ac = THEME[kose]
    sub = GR if kose == "bulten" else BL
    return f"""*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Bitter,serif;background:{bg};color:{fg}}}
.A{{font-family:Anton,Impact,sans-serif;font-weight:400}}.K{{font-family:'Archivo Black',sans-serif}}
.top{{position:absolute;top:66px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px}}
.top img{{width:60px;height:60px;border-radius:50%;{'border:3px solid '+BL if kose=='perde' else ''}}}
.top span{{font-size:24px;letter-spacing:.14em}}
.kose{{position:absolute;top:160px;left:0;right:0;text-align:center;font-size:132px;line-height:1;text-shadow:7px 7px 0 {sh}}}
.ksub{{position:absolute;top:312px;left:0;right:0;text-align:center;font-size:26px;letter-spacing:.22em;color:{sub}}}
/* iç sayfa başlığı: köşe adı küçük, sayfa başlığı büyük */
.ihead{{position:absolute;top:150px;left:90px;right:90px;text-align:center}}
.ihead .ks{{font-size:26px;letter-spacing:.22em;color:{sub}}}
.ihead .pt{{font-size:96px;line-height:1.05;margin-top:12px;text-shadow:6px 6px 0 {sh}}}
.body{{position:absolute;left:90px;right:90px}}
.foot{{position:absolute;bottom:60px;left:90px;right:90px;display:flex;align-items:center;font-size:22px;letter-spacing:.06em}}
.foot .src{{font-family:Bitter,serif;font-weight:600;letter-spacing:0;font-size:24px;opacity:.9}}
.foot .nav{{margin-left:auto;display:flex;align-items:center;gap:10px;font-family:'Archivo Black',sans-serif;letter-spacing:.12em}}
.dot{{width:14px;height:14px;border:3px solid {fg}}}.dot.on{{background:{ac};border-color:{ac}}}
.lg{{width:74px;height:74px;object-fit:contain;flex:none}}
.ph{{display:flex;align-items:center;justify-content:center;font:20px 'Archivo Black';border:3px solid {fg};border-radius:50%}}
.cl{{height:54px;width:auto}}
"""

def foot(i, n, src, last=False):
    dots = "".join(f'<span class="dot{" on" if k == i else ""}"></span>' for k in range(n)) if n > 1 else ""
    kay = "" if last or n == 1 else "<span>KAYDIR →</span>"
    return f'<div class=foot><span class=src>Kaynak: {src}</span><span class=nav>{dots}{kay}</span></div>' if src else \
           f'<div class=foot><span class=nav>{dots}{kay}</span></div>'

def top():
    return f'<div class=top><img src="{LOGO}"><span class=K>FORKAS ARENA</span></div>'

def cover_head(kose):
    n, s = KOSE[kose]
    return top() + f'<div class="A kose">{n}</div><div class="K ksub">{s}</div>'

def inner_head(kose, title):
    return top() + f'<div class=ihead><div class="K ks">{KOSE[kose][0]}</div><div class="A pt">{title}</div></div>'

# ---------- ARENA BÜLTEN ----------
def bulten_cover(p):
    h, a = p["home"], p["away"]
    hs, as_ = p["score"].split("-")
    win = "a" if int(as_) > int(hs) else ("h" if int(hs) > int(as_) else "")
    return f"""<div class=stripe></div>{cover_head('bulten')}
<div class=mid><div class="K kick">{p['date']}</div>
<div class=score>{logo(h)}<span class="A {'w' if win=='h' else ''}">{hs}</span><b class=A>–</b><span class="A {'w' if win=='a' else ''}">{as_}</span>{logo(a)}</div>
<div class=cap>{h} – {a} · {p['comp']}</div>
<div class=today><span class=K>BUGÜN</span> {p['today']}</div></div>""", f"""
.stripe{{position:absolute;right:0;top:0;bottom:0;width:26px;background:repeating-linear-gradient(180deg,{GR} 0 60px,{PA} 60px 80px)}}
.mid{{position:absolute;top:440px;left:80px;right:80px;text-align:center}}
.kick{{font-size:30px;letter-spacing:.2em;color:{GR}}}
.score{{display:flex;align-items:center;justify-content:center;gap:34px;margin-top:34px}}
.score .lg{{width:150px;height:150px;background:{PA};border-radius:50%;padding:14px}}
.score span{{font-size:220px;line-height:1}}.score b{{font-size:120px;color:{GR}}}.score .w{{text-shadow:9px 9px 0 {GR}}}
.cap{{font-size:38px;font-weight:600;margin-top:22px}}
.today{{display:inline-block;margin-top:70px;font-size:36px;font-weight:600;border-top:4px solid {GR};border-bottom:4px solid {GR};padding:20px 14px}}
.today span{{color:{GR};letter-spacing:.14em;margin-right:14px;font-size:30px}}"""

def bulten_results(p):
    out = ""
    for g in p["groups"]:
        rows = "".join(f'<div class=r>{logo(h)}<span class="t K">{h}</span><span class="s A">{s}</span><span class="t K ar">{a}</span>{logo(a)}</div>' for h, s, a in g["rows"])
        out += f'<div class=g><div class="gh K">{comp_logo(g["comp"])}<span>{g["comp"]}</span></div>{rows}</div>'
    return inner_head("bulten", p["title"]) + f'<div class="body" style="top:400px">{out}</div>', f"""
.g{{margin-bottom:40px}}.gh{{display:flex;align-items:center;gap:16px;font-size:26px;letter-spacing:.16em;color:{GR};padding-bottom:12px;border-bottom:5px solid {PA}}}
.gh .cl{{background:{PA};border-radius:10px;padding:6px;height:56px}}
.r{{display:flex;align-items:center;gap:18px;padding:16px 0;border-bottom:3px dashed rgba(239,230,210,.45)}}
.r .t{{flex:1;font-size:34px;line-height:1.15;text-transform:uppercase}}.r .ar{{text-align:right}}
.r .s{{font-size:64px;min-width:150px;text-align:center;color:{PA};text-shadow:4px 4px 0 {GR}}}
.r .lg{{background:{PA};border-radius:50%;padding:8px}}"""

def bulten_program(p):
    rows = "".join(f'<div class=r><span class="h A">{t}</span><div class=m><div class=tm>{logo(h)}<span class=K>{h}</span></div><div class=tm>{logo(a)}<span class=K>{a}</span></div><div class=ch>{c}</div></div></div>' for t, h, a, c in p["rows"])
    return inner_head("bulten", p["title"]) + f'<div class="body" style="top:400px;bottom:200px;display:flex;flex-direction:column;justify-content:center">{rows}</div>', f"""
.r{{display:flex;align-items:center;gap:28px;padding:40px 0;border-bottom:3px dashed rgba(239,230,210,.45)}}
.r .h{{font-size:84px;line-height:1;color:{PA};text-shadow:5px 5px 0 {GR};width:210px;flex:none}}
.m{{flex:1;min-width:0}}.tm{{display:flex;align-items:center;gap:16px;font-size:34px;text-transform:uppercase;padding:6px 0}}
.tm .lg{{width:62px;height:62px;background:{PA};border-radius:50%;padding:7px}}
.ch{{margin-top:12px;font-size:30px;font-weight:600;color:{GR}}}"""

# ---------- DEV EKRAN ----------
def ekran_cover(p):
    return cover_head("ekran") + f"""<div class=screen><div class="A num">{p['number']}</div><div class="K unit">{p['unit']}</div></div>
<div class=line>{p['line']}</div>""", f"""
.screen{{position:absolute;top:420px;left:80px;right:80px;height:430px;background:{NV};border:10px solid {BL};box-shadow:14px 14px 0 {GR};
 display:flex;flex-direction:column;align-items:center;justify-content:center;background-image:radial-gradient(rgba(46,204,113,.18) 2px,transparent 2.5px);background-size:14px 14px}}
.num{{font-size:250px;line-height:1;color:{GR};text-shadow:0 0 28px rgba(46,204,113,.55)}}
.unit{{font-size:36px;letter-spacing:.24em;color:{PA};margin-top:10px}}
.line{{position:absolute;top:920px;left:110px;right:110px;text-align:center;font-size:46px;font-weight:700;line-height:1.45}}"""

# ---------- PERDE ARKASI ----------
def perde_cover(p):
    return cover_head("perde") + f"""<div class=plate><div class="A yr">{p['number']}</div><div class=t>{p['line']}</div><div class="K pf">{p.get('footer','')}</div></div>""", f"""
.plate{{position:absolute;top:420px;left:110px;right:110px;background:{PA};border:8px solid {BL};border-radius:24px 24px 6px 6px;text-align:center;padding:56px 50px 50px;
 box-shadow:inset 0 0 0 14px {PA},inset 0 0 0 18px {BL},12px 12px 0 {BL}}}
.yr{{font-size:230px;line-height:1.05;text-shadow:8px 8px 0 {GR}}}
.t{{font-size:46px;font-weight:700;line-height:1.45;margin-top:22px;color:{INK}}}
.pf{{margin-top:30px;font-size:24px;letter-spacing:.2em;color:{BL}}}"""

def perde_facts(p):
    items = "".join(f'<div class=it><span class="k A">{k}</span><span class=v>{v}</span></div>' for k, v in p["items"])
    return inner_head("perde", p["title"]) + f'<div class=kk><span class=K>{p["kicker"]}</span></div><div class="card">{items}</div>', f"""
.kk{{position:absolute;top:380px;left:0;right:0;text-align:center}}
.kk span{{display:inline-block;background:{BL};color:{PA};font-size:26px;letter-spacing:.14em;padding:10px 22px;transform:rotate(-1.5deg);box-shadow:5px 5px 0 {PA}}}
.card{{position:absolute;top:480px;left:90px;right:90px;background:{PA};border:6px solid {BL};box-shadow:12px 12px 0 {BL};padding:16px 44px}}
.it{{display:flex;align-items:center;gap:30px;padding:26px 0;border-bottom:3px dashed rgba(30,58,138,.35)}}.it:last-child{{border:0}}
.it .k{{font-size:56px;line-height:1;color:{BL};width:250px;flex:none;text-shadow:4px 4px 0 {GR}}}
.it .v{{flex:1;font-size:36px;font-weight:600;line-height:1.4;color:{INK}}}"""

RENDER = {("bulten", "cover"): bulten_cover, ("bulten", "results"): bulten_results, ("bulten", "program"): bulten_program,
          ("ekran", "cover"): ekran_cover, ("perde", "cover"): perde_cover, ("perde", "facts"): perde_facts}

def main(spec_path, out):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    kose, pages = spec["kose"], spec["pages"]
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, p in enumerate(pages):
            body, extra = RENDER[(kose, p["type"])](p)
            html = f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{css(kose)}{extra}</style></head><body>{body}{foot(i, len(pages), p.get('source',''), i == len(pages)-1)}</body></html>"
            pg.set_content(html); pg.wait_for_timeout(250)
            # taşma kontrolü: içerik alt bilginin üstünde mi?
            over = pg.evaluate("""()=>{const f=document.querySelector('.foot').getBoundingClientRect().top;
              let m=0;document.querySelectorAll('.body,.card,.plate,.line,.mid').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});return f-m}""")
            if over < 90: print(f"UYARI sayfa {i+1} sıkışık: alt boşluk {int(over)} px")
            f = out / f"{i+1:02d}-{kose}-{p['type']}.jpg"
            pg.screenshot(path=str(f), type="jpeg", quality=92); print(f)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
