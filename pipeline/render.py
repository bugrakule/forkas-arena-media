#!/usr/bin/env python3
"""Forkas Arena kart üretici.

Kullanım:  python3 render.py spec.json cikti_klasoru
spec.json: {"slides": [ {...}, {...} ]}  — her slayt bir görsel olur.

Slayt türleri (type):
  cover  : seri etiketi, büyük başlık, alt başlık            (post 1080x1350)
  stat   : büyük sayı, etiket, açıklama                       (post)
  list   : başlık + sıralı satırlar [ [sıra, isim, değer], ...] (post)
  text   : başlık + paragraf                                   (post)
  story  : hikâye 1080x1920; başlık, büyük sayı veya metin, alt not
Her slaytta isteğe bağlı: tag (seri etiketi), source (kaynak satırı).
Çıktı: JPEG (Instagram JPEG ister) + aynı adla PNG.
"""
import html, json, os, subprocess, sys, tempfile

GREEN = "#2ECC71"; BLUE = "#1E3A8A"; NAVY = "#0B1D2A"; WHITE = "#FFFFFF"

MARK = f'''<svg viewBox="0 0 1080 1080" width="{{s}}" height="{{s}}" aria-hidden="true">
<rect width="1080" height="1080" rx="540" fill="{GREEN}"/>
<g transform="translate(540 540) scale(1.4595) translate(-540 -540)">
<clipPath id="mc{{id}}"><circle cx="540" cy="540" r="330"/></clipPath>
<circle cx="540" cy="540" r="330" fill="{BLUE}"/>
<g clip-path="url(#mc{{id}})"><g transform="rotate(-20 540 540)" stroke="#fff" stroke-width="40" stroke-linecap="round" fill="none">
<path d="M300 540 Q420 548 530 540"/><path d="M530 540 Q660 525 860 270"/><path d="M530 540 Q660 555 860 810"/></g></g>
<g transform="rotate(-20 540 540)"><circle cx="300" cy="540" r="56" fill="{GREEN}" stroke="#fff" stroke-width="12"/></g>
</g></svg>'''

CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{{W}}px;height:{{H}}px;overflow:hidden;font-family:Inter,sans-serif;color:{WHITE};background:{BLUE};position:relative}}
.deco1{{position:absolute;border-radius:50%;background:{GREEN}}}
.deco2{{position:absolute;border-radius:50%;border:40px solid {WHITE};opacity:.12}}
.wrap{{position:absolute;inset:0;padding:{{PAD}}px 90px;display:flex;flex-direction:column}}
.tag{{align-self:flex-start;background:{GREEN};color:{NAVY};font-weight:800;font-size:30px;letter-spacing:.14em;padding:14px 26px;border-radius:999px;text-transform:uppercase}}
.body{{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px}}
h1{{font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.02em}}
h2{{font-weight:800;font-size:64px;line-height:1.08;letter-spacing:-.015em}}
.sub{{font-size:40px;line-height:1.35;color:#DCE6FF;font-weight:500}}
.big{{font-weight:800;font-size:300px;line-height:.9;letter-spacing:-.04em;color:{GREEN}}}
.label{{font-weight:700;font-size:54px;line-height:1.12}}
.p{{font-size:42px;line-height:1.42;color:#E6EDFF;font-weight:500}}
.row{{display:flex;align-items:center;gap:30px;padding:24px 0;border-bottom:3px solid rgba(255,255,255,.14);font-size:44px;font-weight:600}}
.row .r{{width:70px;height:70px;border-radius:50%;background:{GREEN};color:{NAVY};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;flex:none}}
.row .n{{flex:1}}
.row .v{{font-weight:800;color:{GREEN}}}
.foot{{display:flex;align-items:center;gap:20px;font-size:28px;color:#C9D6F5;font-weight:500}}
.foot .h{{font-weight:800;color:{WHITE};letter-spacing:.02em}}
.foot .src{{margin-left:auto;text-align:right;max-width:60%}}
"""

def esc(s): return html.escape(str(s or ""))

def slide_html(sl, i):
    story = sl.get("type") == "story"
    W, H = 1080, (1920 if story else 1350)
    pad = 250 if story else 90
    tag = f'<div class="tag">{esc(sl.get("tag"))}</div>' if sl.get("tag") else ''
    t = sl.get("type")
    if t == "cover":
        body = f'<h1>{esc(sl.get("title"))}</h1><div class="sub">{esc(sl.get("subtitle"))}</div>'
    elif t == "stat":
        body = f'<div class="big">{esc(sl.get("number"))}</div><div class="label">{esc(sl.get("label"))}</div><div class="p">{esc(sl.get("text"))}</div>'
    elif t == "list":
        rows = "".join(f'<div class="row"><div class="r">{esc(r[0])}</div><div class="n">{esc(r[1])}</div><div class="v">{esc(r[2])}</div></div>' for r in sl.get("rows", []))
        body = f'<h2>{esc(sl.get("title"))}</h2><div>{rows}</div>'
    elif t == "text":
        body = f'<h2>{esc(sl.get("title"))}</h2><div class="p">{esc(sl.get("text"))}</div>'
    elif story:
        mid = f'<div class="big" style="font-size:260px">{esc(sl["number"])}</div>' if sl.get("number") else ''
        body = f'<h1 style="font-size:92px">{esc(sl.get("title"))}</h1>{mid}<div class="p">{esc(sl.get("text"))}</div>'
    else:
        raise SystemExit(f"bilinmeyen tür: {t}")
    d = 760 if story else 620
    deco = (f'<div class="deco1" style="width:{d}px;height:{d}px;right:-{d//3}px;top:-{d//3}px"></div>'
            f'<div class="deco2" style="width:{d-120}px;height:{d-120}px;left:-{d//2}px;bottom:-{d//3}px"></div>')
    foot = (f'<div class="foot">{MARK.format(s=64, id=i)}<span class="h">@forkasarena</span>'
            f'<span class="src">{"Kaynak: " + esc(sl["source"]) if sl.get("source") else ""}</span></div>')
    css = CSS.replace("{W}", str(W)).replace("{H}", str(H)).replace("{PAD}", str(pad))
    return W, H, f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>{deco}<div class="wrap">{tag}<div class="body">{body}</div>{foot}</div></body></html>'

def render(spec_path, out_dir):
    spec = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    outs = []
    for i, sl in enumerate(spec["slides"], 1):
        W, H, doc = slide_html(sl, i)
        name = sl.get("name") or f"{i:02d}"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(doc); hp = f.name
        png = os.path.join(out_dir, name + ".png")
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={W},{H}", f"--screenshot={png}", "file://" + hp],
                       check=True, capture_output=True)
        jpg = os.path.join(out_dir, name + ".jpg")
        from PIL import Image
        Image.open(png).convert("RGB").save(jpg, quality=92)
        outs.append(jpg)
    print("\n".join(outs))

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
