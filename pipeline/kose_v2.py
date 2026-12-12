"""Forkas Arena — görsel kimlik v2 (editoryal sistem). Şartname: docs/tasarim-sistemi-v2.md
Kullanım: python3 pipeline/kose_v2.py <spec.json> <çıktı_klasörü>
spec: {"kose": "bulten|ekran|perde", "no": "001", "pages": [ {...} ]}
Tuval 1080x1350 · kenar 68 · 12 kolon (64 + 16 oluk) · 8 px taban ızgara.
Aileler: Barlow Condensed (başlık/skor/rakam) · Manrope (okuma) · IBM Plex Mono (mikro tipografi).
"""
import base64, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import render as RN
from playwright.sync_api import sync_playwright

R = pathlib.Path(__file__).resolve().parent.parent
NAVY, GREEN, CREAM, WHITE, INK = "#1E3A8A", "#2ECC71", "#EFE6D2", "#FFFFFF", "#0E1B3D"
NAVY_D, GREEN_D = "#16306F", "#27B864"          # yardımcı tonlar
M, R_EDGE, W, H = 68, 1012, 1080, 1350
LOGO = "data:image/svg+xml;base64," + base64.b64encode((R / "brand/logo.svg").read_bytes()).decode()
KOSE = {"bulten": "ARENA BÜLTEN", "ekran": "DEV EKRAN", "perde": "PERDE ARKASI"}
PAL = {  # zemin, ana yazı, ikincil yazı, vurgu, çizgi
    "bulten": (NAVY, CREAM, "rgba(239,230,210,.62)", GREEN, "rgba(239,230,210,.28)"),
    "ekran":  (WHITE, NAVY, "rgba(30,58,138,.6)", GREEN, "rgba(30,58,138,.22)"),
    "perde":  (GREEN, NAVY, "rgba(30,58,138,.72)", CREAM, "rgba(30,58,138,.35)"),
}

def logo(team, s):
    u = RN.logo_uri(team)
    return (f'<span class=lg style="width:{s}px;height:{s}px"><img src="{u}"></span>' if u
            else f'<span class="lg mono" style="width:{s}px;height:{s}px">{team[:3]}</span>')

def base_css(k):
    bg, fg, fg2, ac, ln = PAL[k]
    lgbg = CREAM if k == "bulten" else ("transparent")
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{bg};color:{fg};font-family:Manrope,sans-serif}}
.a{{position:absolute}}
.mono{{font-family:'IBM Plex Mono',monospace;font-weight:500;text-transform:uppercase;letter-spacing:.14em}}
.d{{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase}}
.fg2{{color:{fg2}}}.ac{{color:{ac}}}
.rule{{position:absolute;left:{M}px;right:{W-R_EDGE}px;height:1px;background:{fg}}}
.rule.l{{background:{ln}}}
.lg{{display:inline-flex;align-items:center;justify-content:center;flex:none;border-radius:50%;background:{lgbg};font-size:16px}}
.lg img{{width:72%;height:72%;object-fit:contain}}
svg.tx{{position:absolute;inset:0;pointer-events:none}}
"""

GRAIN = """<svg class=tx width=1080 height=1350><filter id="g"><feTurbulence type=fractalNoise baseFrequency=".85" numOctaves="3" seed="7"/>
<feColorMatrix values="0 0 0 0 {c}  0 0 0 0 {c}  0 0 0 0 {c}  0 0 0 {o} 0"/></filter><rect width="1080" height="1350" filter="url(#g)"></rect></svg>"""

def chrome(k, no, page, total, source, fg):
    pg = f"{page:02d} / {total:02d}" if total > 1 else ""
    return (f'<img class=a src="{LOGO}" style="left:{M}px;top:62px;width:34px;height:34px;border-radius:50%">'
            f'<div class="a mono" style="left:{M+48}px;top:69px;font-size:18px">FORKAS ARENA</div>'
            f'<div class="a mono" style="right:{W-R_EDGE}px;top:69px;font-size:18px;text-align:right">{KOSE[k]} · NO. {no}</div>'
            f'<div class=rule style="top:116px"></div>'
            f'<div class=rule style="top:1262px"></div>'
            f'<div class="a mono fg2" style="left:{M}px;top:1282px;font-size:18px;letter-spacing:.06em">{("KAYNAK: " + source) if source else ""}</div>'
            f'<div class="a mono" style="right:{W-R_EDGE}px;top:1282px;font-size:18px">{pg}{"  →" if total > 1 and page < total else ""}</div>')

# ======================= ARENA BÜLTEN =======================
def bulten_cover(p, i, n, no):
    hs, as_ = [x.strip() for x in p["score"].split("-")]
    return f"""
<div class="a d" style="left:{M}px;top:150px;font-weight:800;font-size:132px;line-height:.86;letter-spacing:-.005em">ARENA<br>BÜLTEN</div>
<div class="a mono" style="right:{W-R_EDGE}px;top:196px;font-size:20px;text-align:right;line-height:1.6">{p['date']}<br><span class=ac>{p['day']}</span></div>
<div class=a style="left:{M}px;right:{W-R_EDGE}px;top:392px;height:8px;background:{GREEN}"></div>
<div class=rule style="top:408px"></div>
<div class=a style="left:{M}px;top:468px;display:flex;align-items:center;gap:20px">{logo(p['home'],96)}<span class=d style="font-weight:700;font-size:56px;letter-spacing:.01em">{p['home']}</span></div>
<div class=a style="right:{W-R_EDGE}px;top:468px;display:flex;align-items:center;gap:20px;flex-direction:row-reverse">{logo(p['away'],96)}<span class=d style="font-weight:700;font-size:56px;letter-spacing:.01em">{p['away']}</span></div>
<div class="a d" style="left:0;right:0;top:560px;text-align:center;font-weight:800;font-size:430px;line-height:.82;letter-spacing:-.02em">{hs}<span style="color:{GREEN};font-weight:300;margin:0 .04em">–</span>{as_}</div>
<div class=a style="left:0;right:0;top:948px;text-align:center;font-weight:600;font-size:30px;letter-spacing:.01em">{p['goals']}</div>
<div class=rule style="top:1068px"></div>
<div class="a mono ac" style="left:{M}px;top:1110px;font-size:20px">BUGÜN</div>
<div class="a d" style="left:{M+180}px;top:1088px;font-weight:600;font-size:60px;line-height:1">{p['today']}</div>
<div class="rule l" style="top:1190px"></div>"""

def bulten_results(p, i, n, no):
    rows, y = "", 400
    for g in p["groups"]:
        rows += (f'<div class="a mono ac" style="left:{M}px;top:{y}px;font-size:20px">{g["comp"]}</div>'
                 f'<div class=rule style="top:{y+38}px"></div>')
        y += 58
        for h, s, a in g["rows"]:
            hs, as_ = s.split("-")
            rows += (f'<div class=a style="left:{M}px;width:378px;top:{y}px;height:132px;display:flex;align-items:center;justify-content:flex-end;gap:20px">'
                     f'<span class=d style="font-weight:600;font-size:50px;line-height:1;text-align:right">{h}</span>{logo(h,72)}</div>'
                     f'<div class="a d" style="left:446px;width:188px;top:{y}px;height:132px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:88px">{hs}<span style="color:{GREEN};font-weight:300;margin:0 10px">–</span>{as_}</div>'
                     f'<div class=a style="left:634px;width:378px;top:{y}px;height:132px;display:flex;align-items:center;gap:20px">'
                     f'{logo(a,72)}<span class=d style="font-weight:600;font-size:50px;line-height:1">{a}</span></div>'
                     f'<div class="rule l" style="top:{y+132}px"></div>')
            y += 133
        y += 46
    return (f'<div class="a d" style="left:{M}px;top:142px;font-weight:800;font-size:168px;line-height:.86">{p["title"]}</div>'
            f'<div class="a mono fg2" style="right:{W-R_EDGE}px;top:254px;font-size:18px;text-align:right">ARENA BÜLTEN<br>{p.get("date","")}</div>'
            f'<div class=a style="left:{M}px;right:{W-R_EDGE}px;top:318px;height:8px;background:{GREEN}"></div>' + rows)

def bulten_program(p, i, n, no):
    out, y = "", 372
    for k, (t, h, a, c, big) in enumerate(p["rows"]):
        if big:
            out += (f'<div class=a style="left:{M}px;right:{W-R_EDGE}px;top:{y}px;height:6px;background:{GREEN}"></div>'
                    f'<div class="a d ac" style="left:{M}px;top:{y+40}px;font-weight:800;font-size:236px;line-height:.82">{t}</div>'
                    f'<div class="a mono" style="right:{W-R_EDGE}px;top:{y+46}px;font-size:20px;text-align:right">{c}</div>'
                    f'<div class=a style="left:{M}px;top:{y+262}px;display:flex;align-items:center;gap:24px">{logo(h,120)}<span class=d style="font-weight:700;font-size:92px;line-height:1">{h}</span></div>'
                    f'<div class=a style="left:{M}px;top:{y+402}px;display:flex;align-items:center;gap:24px">{logo(a,120)}<span class=d style="font-weight:700;font-size:92px;line-height:1">{a}</span></div>')
            y += 490
        else:
            out += (f'<div class=rule style="top:{y}px"></div>'
                    f'<div class="a d" style="left:{M}px;top:{y+26}px;font-weight:800;font-size:104px;line-height:.86">{t}</div>'
                    f'<div class=a style="left:300px;top:{y+24}px;display:flex;align-items:center;gap:14px">{logo(h,60)}<span class=d style="font-weight:600;font-size:44px">{h}</span>'
                    f'<span class=fg2 style="font-size:28px;margin:0 6px">–</span>{logo(a,60)}<span class=d style="font-weight:600;font-size:44px">{a}</span></div>'
                    f'<div class="a mono fg2" style="left:300px;top:{y+100}px;font-size:19px">{c}</div>')
            y += 200
    return (f'<div class="a d" style="left:{M}px;top:142px;font-weight:800;font-size:168px;line-height:.86">{p["title"]}</div>'
            f'<div class="a mono fg2" style="right:{W-R_EDGE}px;top:254px;font-size:18px;text-align:right">ARENA BÜLTEN<br>{p.get("date","")}</div>'
            f'<div class=a style="left:{M}px;right:{W-R_EDGE}px;top:318px;height:8px;background:{GREEN}"></div>' + out)

# ======================= DEV EKRAN =======================
def ekran(p, i, n, no):
    a, b = p["range"]                         # zaman çizelgesi aralığı (dakika)
    x0, x1 = M, R_EDGE
    X = lambda m: x0 + (x1 - x0) * m / 90
    ticks = "".join(f'<div class=a style="left:{X(m):.1f}px;top:{1132 if m % 15 else 1124}px;width:1px;height:{10 if m % 15 else 18}px;background:{NAVY}"></div>' for m in range(0, 91, 5))
    labs = "".join(f'<div class="a mono fg2" style="left:{X(m)-30:.1f}px;width:60px;text-align:center;top:1152px;font-size:17px;letter-spacing:.04em">{m}\'</div>' for m in (0, 45, 90))
    seg = (f'<div class=a style="left:{X(a):.1f}px;width:{X(b)-X(a):.1f}px;top:1118px;height:28px;background:{GREEN}"></div>'
           f'<div class="a mono" style="left:{X(a)-40:.1f}px;width:80px;text-align:center;top:1084px;font-size:17px;letter-spacing:.04em">{a}\'</div>'
           f'<div class="a mono" style="left:{X(b)-40:.1f}px;width:80px;text-align:center;top:1084px;font-size:17px;letter-spacing:.04em">{b}\'</div>')
    return f"""
<div class=a style="left:0;right:0;top:880px;height:300px;background:{CREAM}"></div>
<div class="a d" style="left:{M}px;top:146px;font-weight:800;font-size:64px;line-height:1">DEV EKRAN</div>
<div class="a mono fg2" style="left:{M}px;top:218px;font-size:18px">GÜNÜN RAKAMI · NO. {no}</div>
<div class="a d" style="left:52px;top:196px;font-weight:200;font-size:820px;line-height:.82;letter-spacing:-.035em">{p['number']}</div>
<div class=a style="left:700px;top:676px;width:8px;height:120px;background:{GREEN}"></div>
<div class="a d" style="left:728px;top:666px;font-weight:700;font-size:72px;line-height:.92">{p['unit'].replace(' ', '<br>', 1)}</div>
<div class=a style="left:{M}px;top:920px;width:640px;font-weight:600;font-size:38px;line-height:1.32;letter-spacing:-.01em;color:{INK}">{p['line']}</div>
<div class="a mono" style="right:{W-R_EDGE}px;top:928px;font-size:17px;text-align:right">{p['meta']}</div>
<div class=a style="left:{x0}px;right:{W-x1}px;top:1132px;height:2px;background:{NAVY}"></div>
{ticks}{labs}{seg}"""

# ======================= PERDE ARKASI =======================
def regmark(x, y):
    return (f'<div class=a style="left:{x-14}px;top:{y}px;width:28px;height:1.5px;background:{NAVY}"></div>'
            f'<div class=a style="left:{x}px;top:{y-14}px;width:1.5px;height:28px;background:{NAVY}"></div>'
            f'<div class=a style="left:{x-8}px;top:{y-8}px;width:16px;height:16px;border:1.5px solid {NAVY};border-radius:50%"></div>')

def perde_cover(p, i, n, no):
    return f"""
<div class="a d" style="left:{M}px;top:146px;font-weight:800;font-size:112px;line-height:.86">PERDE<br>ARKASI</div>
<div class="a mono" style="right:{W-R_EDGE}px;top:158px;font-size:20px;text-align:right;line-height:1.7">BİLİYOR MUYDUN?<br><span class=fg2>ARŞİV · {no}</span></div>
<div class=rule style="top:362px"></div><div class=rule style="top:368px"></div>
<div class="a d" style="left:0;right:0;top:404px;text-align:center;font-weight:800;font-size:420px;line-height:.82;letter-spacing:-.02em;color:{CREAM};transform:translate(9px,9px)">{p['number']}</div>
<div class="a d" style="left:0;right:0;top:404px;text-align:center;font-weight:800;font-size:420px;line-height:.82;letter-spacing:-.02em;color:{NAVY}">{p['number']}</div>
<div class=a style="left:150px;right:150px;top:790px;text-align:center;font-weight:700;font-size:44px;line-height:1.3;letter-spacing:-.01em">{p['line']}</div>
<div class=rule style="top:980px;left:340px;right:340px"></div>
<div class="a mono" style="left:0;right:0;top:1006px;text-align:center;font-size:22px;letter-spacing:.26em">{p['footer']}</div>
{regmark(M+14, 1200)}{regmark(R_EDGE-14, 1200)}"""

def perde_facts(p, i, n, no):
    (k1, v1), (k2, v2), (k3, v3), (k4, v4) = p["items"]
    num = lambda k, v, x, w, idx: (f'<div class="a mono fg2" style="left:{x}px;top:420px;font-size:16px">{idx}</div>'
                                   f'<div class="a d" style="left:{x}px;top:446px;font-weight:800;font-size:220px;line-height:.82">{k}</div>'
                                   f'<div class=a style="left:{x}px;width:{w}px;top:640px;font-weight:600;font-size:32px;line-height:1.32">{v}</div>')
    row = lambda k, v, y, idx: (f'<div class=rule style="top:{y}px"></div>'
                                f'<div class="a mono fg2" style="left:{M}px;top:{y+30}px;font-size:16px">{idx}</div>'
                                f'<div class="a d" style="left:{M+60}px;top:{y+22}px;font-weight:800;font-size:76px;line-height:.9">{k}</div>'
                                f'<div class=a style="left:470px;width:542px;top:{y+30}px;font-weight:600;font-size:32px;line-height:1.32">{v}</div>')
    return (f'<div class="a d" style="left:{M}px;top:146px;font-weight:800;font-size:128px;line-height:.86">{p["title"].replace(" ", "<br>", 1)}</div>'
            f'<div class="a mono fg2" style="right:{W-R_EDGE}px;top:176px;font-size:18px;text-align:right;line-height:1.7">PERDE ARKASI<br>ARŞİV · {no}</div>'
            f'<div class=rule style="top:388px"></div><div class=rule style="top:394px"></div>'
            + num(k1, v1, M, 420, "01") + f'<div class=a style="left:532px;top:420px;width:1px;height:330px;background:{NAVY}"></div>'
            + num(k2, v2, 572, 440, "02") + row(k3, v3, 800, "03") + row(k4, v4, 990, "04"))

PAGES = {("bulten", "cover"): bulten_cover, ("bulten", "results"): bulten_results, ("bulten", "program"): bulten_program,
         ("ekran", "cover"): ekran, ("perde", "cover"): perde_cover, ("perde", "facts"): perde_facts}
GRAIN_OF = {"bulten": ("1", ".05"), "ekran": ("0", ".035"), "perde": ("0", ".06")}

def main(spec_path, out):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    k, no, pages = spec["kose"], spec.get("no", "001"), spec["pages"]
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for i, p in enumerate(pages, 1):
            body = PAGES[(k, p["type"])](p, i, len(pages), no)
            c, o = GRAIN_OF[k]
            doc = (f'<!doctype html><html lang=tr><head><meta charset=utf-8><style>{base_css(k)}</style></head><body>'
                   f'{body}{chrome(k, no, i, len(pages), p.get("source", ""), PAL[k][1])}{GRAIN.format(c=c, o=o)}</body></html>')
            pg = b.new_page(viewport={"width": W, "height": H}); pg.set_content(doc); pg.wait_for_timeout(300)
            warn = pg.evaluate("""()=>{const w=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();
              if(r.width&&(r.right>1046||r.left<34)&&!e.closest('svg')&&e.tagName!=='DIV'||0)w.push(e.className)});return w.slice(0,5)}""")
            if warn: print("UYARI kenar:", warn)
            f = out / f"{i:02d}-{k}.jpg"; pg.screenshot(path=str(f), type="jpeg", quality=93); pg.close(); print(f)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
