#!/usr/bin/env python3
"""Forkas Arena tasarım akımı önerileri: aynı gerçek içerik, 5 farklı tema.
Kullanım: python3 temalar_demo.py cikti_klasoru
"""
import html, os, re, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = open(os.path.join(ROOT, "brand/logo.svg")).read()
LOGO = re.sub(r'width="1080" height="1080"', 'width="100%" height="100%"', LOGO, count=1)
G, B, N = "#2ECC71", "#1E3A8A", "#0B1D2A"
e = lambda s: html.escape(str(s))

COVER = dict(tag="Haftanın Rakamları", kicker="Süper Lig · 14. hafta", title="14. haftanın rakamları",
             subtitle="Gol yağmuru, zirvede tek puan fark ve ligin en sağlam savunması.",
             hl=[("6", "gol", "Beşiktaş'ın Samsunspor'a attığı gol"), ("13", "gol", "Vlahovic'in sezondaki gol sayısı"),
                 ("1", "puan", "Galatasaray ile Trabzonspor arası"), ("8", "gol", "Trabzonspor'un 14 maçta yediği gol")],
             source="AA, Hürriyet, Ajansspor, DHA")
STAT = dict(tag="Haftanın Rakamları", kicker="Beşiktaş 6-2 Samsunspor · 6 Aralık", number="6", unit="gol",
            label="Beşiktaş'tan Samsunspor'a",
            points=["Fabio Miretti ikinci yarıda oyuna girdi ve 3 gol attı.",
                    "Samsunspor, 45. dakikada Joe Mendes'in kırmızı kartıyla 10 kişi kaldı.",
                    "Beşiktaş 6 maçtır yenilmiyor, 29 puanla 3. sırada."],
            source="Hürriyet, Politikam", page=2, total=5)
STORY = dict(tag="Süper Lig", kicker="14. hafta · Pazartesi 7 Aralık · 20.00", home="Kasımpaşa", away="Göztepe",
             score="1-1", text="Haftanın kapanış maçında Göztepe, 88. dakikada attığı golle 1 puanı aldı.",
             info=[("Gol", "Thiemoko Diarra · 55' (Kasımpaşa)"), ("Gol", "André Henrique · 88' (Göztepe)"), ("Devre", "0-0")],
             source="AA Spor, Akşam, Sporx")

def page(css, body, w=1080, h=1350):
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}'
            f'body{{width:{w}px;height:{h}px;overflow:hidden;position:relative}}.logo{{display:inline-block}}{css}</style></head><body>{body}</body></html>')

def logo(px): return f'<span class="logo" style="width:{px}px;height:{px}px">{LOGO}</span>'

# ---------------------------------------------------------------- A. Gazete / editoryal
def gazete():
    css = f"""body{{background:#F2EEE4;color:#141414;font-family:Gelasio,Lora,serif}}
    .pad{{position:absolute;inset:0;padding:70px 80px;display:flex;flex-direction:column}}
    .mast{{display:flex;align-items:center;justify-content:space-between;border-bottom:6px double #141414;padding-bottom:18px}}
    .mast .name{{font-family:Gelasio,serif;font-weight:700;font-size:58px;letter-spacing:-.01em;display:flex;align-items:center;gap:18px}}
    .mast .d{{font-family:Inter;font-size:22px;letter-spacing:.18em;text-transform:uppercase;text-align:right;line-height:1.5}}
    .sec{{display:flex;gap:16px;align-items:center;margin:26px 0 10px;font-family:Inter;font-weight:800;font-size:24px;letter-spacing:.2em;text-transform:uppercase}}
    .sec i{{display:inline-block;width:22px;height:22px;background:{G}}}
    h1{{font-weight:700;font-size:112px;line-height:.98;letter-spacing:-.025em;margin-top:10px}}
    .deck{{font-style:italic;font-size:40px;line-height:1.3;color:#333;margin-top:22px;max-width:880px}}
    .cols{{display:grid;grid-template-columns:1fr 1fr;border-top:2px solid #141414;margin-top:auto}}
    .cols div{{padding:22px 24px 22px 0;border-bottom:1px solid #9a958a}}
    .cols div:nth-child(odd){{border-right:1px solid #9a958a}}.cols div:nth-child(even){{padding-left:24px}}
    .cols b{{font-family:Anton;font-weight:400;font-size:96px;line-height:1;color:{B}}} .cols b small{{font-family:Gelasio;font-size:34px;font-weight:700;color:#141414;margin-left:8px}}
    .cols p{{font-family:Inter;font-size:24px;line-height:1.35;color:#333;margin-top:6px}}
    .src{{font-family:Inter;font-size:20px;color:#555;margin-top:18px;letter-spacing:.04em}}
    .num{{font-family:Anton;font-size:470px;line-height:.82;color:{B};letter-spacing:-.01em}}
    .row{{display:flex;align-items:flex-end;gap:36px;margin-top:20px}}
    .row .side h2{{font-weight:700;font-size:62px;line-height:1.02;letter-spacing:-.02em}}
    .row .side .u{{font-family:Inter;font-weight:800;font-size:30px;letter-spacing:.2em;text-transform:uppercase;color:{G};margin-bottom:14px}}
    .body{{columns:2;column-gap:44px;column-rule:1px solid #9a958a;font-size:30px;line-height:1.42;margin-top:36px;border-top:2px solid #141414;padding-top:22px}}
    .body p{{margin-bottom:16px;break-inside:avoid}} .body p:first-child::first-letter{{font-weight:700;font-size:84px;float:left;line-height:.8;margin:8px 10px 0 0;color:{B}}}
    .foot{{margin-top:auto;display:flex;justify-content:space-between;font-family:Inter;font-size:20px;color:#555;border-top:1px solid #141414;padding-top:14px}}
    .score{{font-family:Anton;font-size:300px;line-height:.85;text-align:center;color:{B};margin:30px 0 10px}}
    .teams{{display:flex;justify-content:space-between;font-weight:700;font-size:60px;border-top:2px solid #141414;border-bottom:2px solid #141414;padding:16px 0}}
    .info div{{display:flex;gap:26px;padding:20px 0;border-bottom:1px solid #9a958a;font-size:34px}} .info small{{font-family:Inter;font-weight:800;font-size:22px;letter-spacing:.18em;text-transform:uppercase;width:120px;padding-top:8px;color:{B}}}"""
    mast = lambda: f'<div class="mast"><div class="name">{logo(64)}Forkas Arena</div><div class="d">Spor sayfası<br>7 Aralık 2026</div></div>'
    c = COVER
    cover = page(css, f'''<div class="pad">{mast()}<div class="sec"><i></i>{e(c["tag"])} · {e(c["kicker"])}</div>
      <h1>{e(c["title"]).capitalize()}</h1><div class="deck">{e(c["subtitle"])}</div>
      <div class="cols">{"".join(f'<div><b>{n}<small>{u}</small></b><p>{e(t)}</p></div>' for n,u,t in c["hl"])}</div>
      <div class="src">Kaynak: {e(c["source"])}</div></div>''')
    s = STAT
    stat = page(css, f'''<div class="pad">{mast()}<div class="sec"><i></i>{e(s["kicker"])}</div>
      <div class="row"><div class="num">{s["number"]}</div><div class="side"><div class="u">{e(s["unit"])}</div><h2>{e(s["label"])}</h2></div></div>
      <div class="body">{"".join(f"<p>{e(p)}</p>" for p in s["points"])}</div>
      <div class="foot"><span>Kaynak: {e(s["source"])}</span><span>Sayfa {s["page"]}/{s["total"]}</span></div></div>''')
    t = STORY
    story = page(css + ".pad{padding:230px 80px 300px}", f'''<div class="pad">{mast()}<div class="sec"><i></i>{e(t["tag"])} · {e(t["kicker"])}</div>
      <div class="score">{t["score"]}</div><div class="teams"><span>{e(t["home"])}</span><span>{e(t["away"])}</span></div>
      <div class="deck" style="margin-top:34px">{e(t["text"])}</div>
      <div class="info" style="margin-top:30px">{"".join(f'<div><small>{e(a)}</small><span>{e(b)}</span></div>' for a,b in t["info"])}</div>
      <div class="foot"><span>Kaynak: {e(t["source"])}</span><span>@forkasarena</span></div></div>''', 1080, 1920)
    return cover, stat, story

# ---------------------------------------------------------------- B. İsviçre tipografisi
def isvicre():
    css = f"""body{{background:#FFFFFF;color:#0A0A0A;font-family:Inter}}
    .g{{position:absolute;inset:0;padding:64px 72px;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:auto auto 1fr auto;column-gap:24px}}
    .top{{grid-column:1/7;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:24px;border-bottom:3px solid #0A0A0A;padding-bottom:20px}}
    .top .b{{display:flex;align-items:center;gap:14px}}
    .k{{grid-column:1/7;display:grid;grid-template-columns:repeat(6,1fr);column-gap:24px;font-size:24px;font-weight:600;padding:18px 0;border-bottom:1px solid #0A0A0A}}
    .k span:first-child{{grid-column:1/3}} .k span:last-child{{grid-column:3/7}}
    .sq{{display:inline-block;width:18px;height:18px;background:{G};margin-right:12px;vertical-align:-1px}}
    h1{{grid-column:1/6;align-self:center;font-family:'Inter Display';font-weight:900;font-size:128px;line-height:.92;letter-spacing:-.045em}}
    .hl{{grid-column:1/7;display:grid;grid-template-columns:repeat(4,1fr);column-gap:24px;border-top:3px solid #0A0A0A;padding-top:18px}}
    .hl b{{display:block;font-family:'Inter Display';font-weight:900;font-size:110px;line-height:.9;letter-spacing:-.05em}}
    .hl b em{{font-style:normal;color:{G}}} .hl small{{display:block;font-weight:700;font-size:22px;margin:8px 0 6px}} .hl p{{font-size:20px;line-height:1.3;color:#444}}
    .f{{grid-column:1/7;display:flex;justify-content:space-between;font-size:20px;color:#444;margin-top:26px}}
    .big{{grid-column:1/7;font-family:'Inter Display';font-weight:900;font-size:700px;line-height:.78;letter-spacing:-.06em;margin-left:-30px;align-self:start;margin-top:10px;margin-bottom:20px}}
    .lab{{grid-column:1/5;font-family:'Inter Display';font-weight:800;font-size:56px;line-height:1.02;letter-spacing:-.03em}}
    .u{{grid-column:5/7;justify-self:end;font-weight:800;font-size:56px;color:{G}}}
    .pts{{grid-column:1/7;display:grid;grid-template-columns:repeat(3,1fr);column-gap:24px;border-top:3px solid #0A0A0A;margin-top:26px;padding-top:16px;font-size:24px;line-height:1.35}}
    .pts b{{display:block;font-size:22px;color:{G};margin-bottom:6px}}"""
    top = lambda r: f'<div class="top"><span class="b">{logo(44)}Forkas Arena</span><span>{r}</span></div>'
    c = COVER
    cover = page(css, f'''<div class="g">{top("07.12.2026")}<div class="k"><span><i class="sq"></i>{e(c["tag"])}</span><span>{e(c["kicker"])}</span></div>
      <h1>{e(c["title"]).capitalize()}</h1>
      <div class="hl">{"".join(f'<div><b>{n}<em>.</em></b><small>{u}</small><p>{e(t)}</p></div>' for n,u,t in c["hl"])}</div>
      <div class="f"><span>Kaynak: {e(c["source"])}</span><span>01 / 05</span></div></div>''')
    s = STAT
    stat = page(css + ".g{grid-template-rows:auto auto auto 1fr auto auto}", f'''<div class="g">{top("02 / 05")}<div class="k"><span><i class="sq"></i>{e(s["tag"])}</span><span>{e(s["kicker"])}</span></div>
      <div class="big">{s["number"]}</div><div class="lab">{e(s["label"])}</div><div class="u">{e(s["unit"])}</div>
      <div class="pts">{"".join(f'<div><b>0{i+1}</b>{e(p)}</div>' for i,p in enumerate(s["points"]))}</div>
      <div class="f"><span>Kaynak: {e(s["source"])}</span><span>@forkasarena</span></div></div>''')
    t = STORY
    story = page(css + ".g{padding:230px 72px 300px;grid-template-rows:auto auto auto 1fr auto}.sc{grid-column:1/7;font-family:'Inter Display';font-weight:900;font-size:300px;line-height:.85;letter-spacing:-.02em;margin-top:60px}.tm{grid-column:1/7;display:flex;justify-content:space-between;font-family:'Inter Display';font-weight:800;font-size:58px;letter-spacing:-.03em;border-top:3px solid #0A0A0A;padding-top:16px;margin-top:20px}.tx{grid-column:1/6;font-size:34px;line-height:1.35;margin-top:40px}.inf{grid-column:1/7;align-self:end}.inf div{display:grid;grid-template-columns:2fr 4fr;border-top:1px solid #0A0A0A;padding:16px 0;font-size:28px}.inf small{font-weight:700;font-size:22px}",
      f'''<div class="g">{top("07.12.2026")}<div class="k"><span><i class="sq"></i>{e(t["tag"])}</span><span>{e(t["kicker"])}</span></div>
      <div class="sc">{t["score"].replace("-"," – ")}</div><div class="tm"><span>{e(t["home"])}</span><span>{e(t["away"])}</span></div>
      <div class="tx">{e(t["text"])}</div>
      <div class="inf">{"".join(f'<div><small>{e(a)}</small><span>{e(b)}</span></div>' for a,b in t["info"])}</div>
      <div class="f"><span>Kaynak: {e(t["source"])}</span><span>@forkasarena</span></div></div>''', 1080, 1920)
    return cover, stat, story

# ---------------------------------------------------------------- C. Retro maç programı
def retro():
    paper = "#EFE6D2"
    css = f"""body{{background:{paper};color:{B};font-family:'Archivo Black',Inter}}
    body::after{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(30,58,138,.13) 1.4px,transparent 1.6px);background-size:9px 9px;pointer-events:none;mix-blend-mode:multiply}}
    .stripes{{position:absolute;left:0;right:0;height:70px;background:repeating-linear-gradient(90deg,{B} 0 60px,{G} 60px 120px,{paper} 120px 140px)}}
    .pad{{position:absolute;inset:0;padding:120px 80px 110px;display:flex;flex-direction:column}}
    .hd{{display:flex;justify-content:space-between;align-items:center;font-size:26px;letter-spacing:.12em;text-transform:uppercase}}
    .hd .b{{display:flex;align-items:center;gap:14px}}
    .tag{{align-self:flex-start;background:{B};color:{paper};font-size:28px;letter-spacing:.14em;text-transform:uppercase;padding:10px 22px;margin-top:40px;transform:rotate(-2deg)}}
    h1{{font-family:Anton;font-weight:400;font-size:190px;line-height:.88;text-transform:uppercase;margin-top:28px;color:{B};text-shadow:7px 7px 0 {G}}}
    .sub{{font-family:Bitter,serif;font-weight:600;font-size:36px;line-height:1.3;color:#2b2b2b;margin-top:22px;max-width:860px}}
    .tick{{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:18px}}
    .tick div{{border:4px solid {B};padding:16px 20px;background:rgba(255,255,255,.35)}}
    .tick b{{font-family:Anton;font-weight:400;font-size:80px;line-height:1}} .tick b small{{font-size:34px;color:{G};margin-left:8px;-webkit-text-stroke:1px {B}}}
    .tick p{{font-family:Bitter;font-weight:600;font-size:22px;line-height:1.3;color:#2b2b2b}}
    .src{{font-family:Bitter;font-size:20px;color:#444;margin-top:16px}}
    .disc{{width:640px;height:640px;border-radius:50%;background:{B};display:flex;align-items:center;justify-content:center;align-self:center;margin-top:24px;box-shadow:16px 16px 0 {G};position:relative}}
    .disc b{{font-family:Anton;font-weight:400;font-size:440px;line-height:1;color:{paper}}}
    .disc small{{position:absolute;bottom:34px;font-size:40px;letter-spacing:.3em;color:{G};text-transform:uppercase}}
    .lab{{font-family:Anton;font-weight:400;font-size:74px;text-transform:uppercase;text-align:center;margin-top:34px;line-height:1}}
    .pts{{font-family:Bitter;font-weight:600;font-size:27px;line-height:1.35;color:#2b2b2b;margin-top:22px}} .pts div{{padding:8px 0;border-top:2px dashed {B}}}"""
    hd = lambda r: f'<div class="hd"><span class="b">{logo(54)}Forkas Arena</span><span>{r}</span></div>'
    c = COVER
    cover = page(css, f'''<div class="stripes" style="top:0"></div><div class="stripes" style="bottom:0"></div><div class="pad">{hd("14. Hafta · Aralık")}
      <div class="tag">{e(c["tag"])}</div><h1>{e(c["kicker"]).split(" · ")[1]}<br>rakamları</h1><div class="sub">{e(c["subtitle"])}</div>
      <div class="tick">{"".join(f'<div><b>{n}<small>{u.upper()}</small></b><p>{e(t)}</p></div>' for n,u,t in c["hl"])}</div>
      <div class="src">Kaynak: {e(c["source"])}</div></div>''')
    s = STAT
    stat = page(css, f'''<div class="stripes" style="top:0"></div><div class="stripes" style="bottom:0"></div><div class="pad">{hd("14. Hafta · Aralık")}<div class="tag" style="margin-top:24px">{e(s["kicker"])}</div>
      <div class="disc" style="width:560px;height:560px"><b>{s["number"]}</b><small>{e(s["unit"])}</small></div><div class="lab">{e(s["label"])}</div>
      <div class="pts">{"".join(f"<div>{e(p)}</div>" for p in s["points"])}</div>
      <div class="src">Kaynak: {e(s["source"])} · {s["page"]}/{s["total"]}</div></div>''')
    t = STORY
    story = page(css + ".pad{padding:250px 80px 320px}.sc{font-family:Anton;font-size:340px;line-height:.9;text-align:center;color:" + B + ";text-shadow:10px 10px 0 " + G + ";margin-top:30px}.tm{display:flex;justify-content:space-between;font-family:Anton;font-size:72px;text-transform:uppercase;border-top:5px solid " + B + ";border-bottom:5px solid " + B + ";padding:10px 0}",
      f'''<div class="stripes" style="top:120px"></div><div class="stripes" style="bottom:200px"></div><div class="pad">{hd("Maç sonu")}
      <div class="tag">{e(t["tag"])} · {e(t["kicker"]).split(" · ")[0]}</div><div class="sc">{t["score"]}</div>
      <div class="tm"><span>{e(t["home"])}</span><span>{e(t["away"])}</span></div><div class="sub">{e(t["text"])}</div>
      <div class="pts" style="margin-top:30px">{"".join(f"<div><b>{e(a)}:</b> {e(b)}</div>" for a,b in t["info"])}</div>
      <div class="src">Kaynak: {e(t["source"])}</div></div>''', 1080, 1920)
    return cover, stat, story

# ---------------------------------------------------------------- D. Bauhaus geometrik
def bauhaus():
    css = f"""body{{background:#F5F3EE;color:{N};font-family:'Archivo Black',Inter}}
    .shape{{position:absolute}}
    .pad{{position:absolute;inset:0;padding:70px 80px;display:flex;flex-direction:column}}
    .hd{{display:flex;align-items:center;gap:16px;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
    .k{{font-family:Inter;font-weight:800;font-size:26px;letter-spacing:.16em;text-transform:uppercase;margin-top:40px}}
    h1{{font-size:120px;line-height:.95;letter-spacing:-.03em;margin-top:18px;max-width:820px}}
    .sub{{font-family:Inter;font-weight:500;font-size:34px;line-height:1.35;margin-top:22px;max-width:720px}}
    .grid4{{margin-top:auto;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
    .cell{{aspect-ratio:1/1.25;display:flex;flex-direction:column;justify-content:space-between;padding:18px}}
    .cell b{{font-size:96px;line-height:.9}} .cell small{{font-family:Inter;font-weight:800;font-size:20px;letter-spacing:.12em;text-transform:uppercase}} .cell p{{font-family:Inter;font-weight:600;font-size:19px;line-height:1.25}}
    .src{{font-family:Inter;font-size:20px;margin-top:16px;color:#444}}"""
    hd = f'<div class="hd">{logo(54)}Forkas Arena</div>'
    c = COVER
    cols = [(B, "#fff", "0"), (G, N, "110px 110px 0 0"), (N, "#fff", "0 110px 0 0"), ("#fff", N, "0")]
    cover = page(css, f'''<div class="shape" style="right:-140px;top:560px;width:440px;height:440px;border-radius:50%;background:{G}"></div>
      <div class="shape" style="right:240px;top:720px;width:200px;height:200px;background:{B}"></div>
      <div class="pad">{hd}<div class="k">{e(c["tag"])} · {e(c["kicker"])}</div><h1>{e(c["title"]).capitalize()}</h1><div class="sub">{e(c["subtitle"])}</div>
      <div class="grid4">{"".join(f'<div class="cell" style="background:{bg};color:{fg};border-radius:{r};{"border:4px solid "+N if bg=="#fff" else ""}"><small>{u}</small><b>{n}</b><p>{e(t)}</p></div>' for (n,u,t),(bg,fg,r) in zip(c["hl"],cols))}</div>
      <div class="src">Kaynak: {e(c["source"])}</div></div>''')
    s = STAT
    stat = page(css, f'''<div class="shape" style="left:80px;top:250px;width:640px;height:640px;border-radius:50%;background:{B}"></div>
      <div class="shape" style="left:620px;top:250px;width:380px;height:320px;background:{G};border-radius:0 0 0 320px"></div>
      <div class="shape" style="left:620px;top:600px;width:200px;height:200px;background:{N}"></div>
      <div class="shape" style="left:80px;top:250px;width:640px;height:640px;display:flex;align-items:center;justify-content:center;font-size:520px;color:#fff;line-height:1">{s["number"]}</div>
      <div class="shape" style="left:650px;top:330px;font-size:64px;color:{N}">{e(s["unit"]).upper()}</div>
      <div class="pad">{hd}<div class="k" style="margin-top:20px">{e(s["kicker"])}</div>
      <div style="margin-top:auto"><h1 style="font-size:64px;max-width:none">{e(s["label"])}</h1>
      <div class="sub" style="font-size:28px;max-width:none">{" ".join(e(p) for p in s["points"])}</div>
      <div class="src">Kaynak: {e(s["source"])} · {s["page"]}/{s["total"]}</div></div></div>''')
    t = STORY
    story = page(css + ".pad{padding:230px 80px 300px}", f'''<div class="shape" style="left:-200px;top:640px;width:760px;height:760px;border-radius:50%;background:{B}"></div>
      <div class="shape" style="right:-200px;top:640px;width:760px;height:760px;border-radius:50%;background:{G};mix-blend-mode:multiply"></div>
      <div class="shape" style="left:0;right:0;top:820px;text-align:center;font-size:330px;color:#fff;line-height:1;letter-spacing:-.02em">{t["score"]}</div>
      <div class="pad">{hd}<div class="k">{e(t["tag"])} · {e(t["kicker"])}</div>
      <h1 style="font-size:84px;margin-top:20px">{e(t["home"])} – {e(t["away"])}</h1>
      <div style="margin-top:auto"><div class="sub" style="max-width:none">{e(t["text"])}</div>
      <div class="sub" style="font-size:28px;max-width:none">{" · ".join(e(b) for a,b in t["info"][:2])}</div>
      <div class="src">Kaynak: {e(t["source"])}</div></div></div>''', 1080, 1920)
    return cover, stat, story

# ---------------------------------------------------------------- E. Neo-brütalist
def brutal():
    lime = "#B8F36B"
    css = f"""body{{background:{lime};color:#000;font-family:Inter}}
    .pad{{position:absolute;inset:0;padding:60px 64px;display:flex;flex-direction:column;gap:22px}}
    .box{{background:#fff;border:5px solid #000;box-shadow:12px 12px 0 #000;padding:24px 28px}}
    .hd{{display:flex;justify-content:space-between;align-items:center}}
    .hd .b{{display:flex;align-items:center;gap:14px;font-family:'Archivo Black';font-size:32px}}
    .mono{{font-family:'DejaVu Sans Mono',monospace;font-size:24px;text-transform:uppercase;letter-spacing:.04em}}
    .chip{{display:inline-block;background:{B};color:#fff;border:4px solid #000;padding:6px 14px;font-family:'DejaVu Sans Mono';font-size:24px;text-transform:uppercase}}
    h1{{font-family:'Archivo Black';font-size:112px;line-height:.92;letter-spacing:-.03em}}
    .hl{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto}}
    .hl .box b{{font-family:'Archivo Black';font-size:92px;line-height:.9}} .hl .box b small{{font-size:30px;margin-left:8px}}
    .hl .box p{{font-weight:600;font-size:23px;line-height:1.3;margin-top:8px}}"""
    hd = lambda r: f'<div class="box hd"><span class="b">{logo(52)}FORKAS ARENA</span><span class="mono">{r}</span></div>'
    c = COVER
    bgs = ["#fff", B, "#fff", G]
    cover = page(css, f'''<div class="pad">{hd("07.12.26")}<div><span class="chip">{e(c["tag"])}</span> <span class="chip" style="background:#fff;color:#000">{e(c["kicker"])}</span></div>
      <div class="box" style="background:{G}"><h1>{e(c["title"]).upper()}</h1><p style="font-weight:600;font-size:32px;line-height:1.3;margin-top:16px">{e(c["subtitle"])}</p></div>
      <div class="hl">{"".join(f'<div class="box" style="background:{bg};color:{"#fff" if bg==B else "#000"}"><b>{n}<small>{u.upper()}</small></b><p>{e(t)}</p></div>' for (n,u,t),bg in zip(c["hl"],bgs))}</div>
      <div class="mono">Kaynak: {e(c["source"])}</div></div>''')
    s = STAT
    stat = page(css, f'''<div class="pad">{hd(f'{s["page"]:02d}/{s["total"]:02d}')}<div><span class="chip">{e(s["kicker"])}</span></div>
      <div class="box" style="background:{B};color:#fff;display:flex;align-items:flex-end;gap:24px;padding:10px 40px 30px"><b style="font-family:'Archivo Black';font-size:440px;line-height:.85">{s["number"]}</b><span style="font-family:'Archivo Black';font-size:80px;color:{lime}">{e(s["unit"]).upper()}</span></div>
      <div class="box"><h1 style="font-size:58px">{e(s["label"])}</h1></div>
      <div class="box" style="font-weight:600;font-size:27px;line-height:1.35">{"".join(f"<div style='padding:6px 0'>→ {e(p)}</div>" for p in s["points"])}</div>
      <div class="mono">Kaynak: {e(s["source"])}</div></div>''')
    t = STORY
    story = page(css + ".pad{padding:220px 64px 300px}", f'''<div class="pad">{hd("MAÇ SONU")}<div><span class="chip">{e(t["tag"])}</span> <span class="chip" style="background:#fff;color:#000">{e(t["kicker"])}</span></div>
      <div class="box" style="background:{B};color:#fff;text-align:center"><div style="font-family:'Archivo Black';font-size:300px;line-height:1">{t["score"]}</div></div>
      <div class="box" style="display:flex;justify-content:space-between;font-family:'Archivo Black';font-size:54px"><span>{e(t["home"]).upper()}</span><span>{e(t["away"]).upper()}</span></div>
      <div class="box" style="font-weight:600;font-size:32px;line-height:1.35">{e(t["text"])}</div>
      <div class="box" style="background:{G};font-weight:600;font-size:26px;line-height:1.4">{"".join(f"<div>→ {e(a)}: {e(b)}</div>" for a,b in t["info"])}</div>
      <div class="mono" style="margin-top:auto">Kaynak: {e(t["source"])}</div></div>''', 1080, 1920)
    return cover, stat, story

THEMES = [("A-gazete", gazete), ("B-isvicre", isvicre), ("C-retro", retro), ("D-bauhaus", bauhaus), ("E-brutal", brutal)]

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for name, fn in THEMES:
            for kind, doc in zip(["kapak", "kart", "hikaye"], fn()):
                h = 1920 if kind == "hikaye" else 1350
                pg = b.new_page(viewport={"width": 1080, "height": h})
                pg.set_content(doc); pg.wait_for_timeout(150)
                pg.screenshot(path=f"{out}/{name}-{kind}.png"); pg.close()
        b.close()
