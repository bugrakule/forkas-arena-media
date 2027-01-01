"""YIL ALMANAĞI REELS (Buğra, 1 Oca 2027): "Her birine özel sayfa yap, müziğin her vuruşunda değişsin,
başlık gelsin, altı 'dın' diye müzikle girsin, kronolojik, görüntüleriyle."

Her olay 8 vuruşluk bir sahne: 0. vuruş fotoğraf + tarih (kesme), 2. vuruş başlık, 4. vuruş sonuç şeridi ("dın"),
ara vuruşlarda ilerleme çubuğu ve armalar nabız gibi atar. Giriş ve kapanış da 8'er vuruş.
Vuruşlar müzikten librosa ile çıkarılır; sahneler tam vuruşta değişir.

Kullanım: python3 pipeline/v4/almanak_reel.py <spec.json> <cikti.mp4> [--onizleme]
spec: {muzik, muzik_atif, baslik, alt, olaylar:[{tarih, baslik, detay, foto?, konum?, armalar?, renk?, tr?, foto_kaynak?}], kapanis}
"""
import json, pathlib, subprocess, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import hikaye as Hk
import tasarim as V
from tasarim import TR, GREEN, INK, CR
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
esc = Hk.esc


def vuruslar(mp3):
    import librosa
    y, sr = librosa.load(mp3, sr=22050)
    _, b = librosa.beat.beat_track(y=y, sr=sr)
    bt = librosa.frames_to_time(b, sr=sr)
    on = librosa.onset.onset_strength(y=y, sr=sr)
    fr = b
    # ölçü başı (1. vuruş) fazı: en güçlü vuruşların düştüğü 4'lük faz
    p = max(range(4), key=lambda k: on[fr[k::4]].mean())
    return bt[p:]


def img(f):
    return V.uri(V.R / "brand" / "foto" / f)


CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#06122e;font-family:Inter,sans-serif;color:#fff}}
.a{{position:absolute}}
@keyframes kb{{from{{transform:scale(1.08)}}to{{transform:scale(1.0)}}}}
@keyframes flash{{0%{{opacity:.75}}100%{{opacity:0}}}}
@keyframes slam{{0%{{opacity:0;transform:scale(1.5)}}60%{{opacity:1;transform:scale(.97)}}100%{{opacity:1;transform:scale(1)}}}}
@keyframes sol{{0%{{opacity:0;transform:translateX(-120px)}}100%{{opacity:1;transform:none}}}}
@keyframes din{{0%{{opacity:0;transform:scale(.4)}}55%{{opacity:1;transform:scale(1.1)}}100%{{opacity:1;transform:scale(1)}}}}
@keyframes sars{{0%{{transform:translate(0,0)}}20%{{transform:translate(-10px,6px)}}40%{{transform:translate(9px,-7px)}}60%{{transform:translate(-6px,4px)}}80%{{transform:translate(4px,-2px)}}100%{{transform:none}}}}
@keyframes nabiz{{0%{{transform:scale(1.12)}}100%{{transform:scale(1)}}}}
@keyframes dolu{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.an{{animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.8,.2,1)}}
.ph{{inset:0;background-size:cover;background-position:center;animation:kb linear both}}
.ph.ust{{inset:auto;left:0;right:0;top:0;height:1240px;transform-origin:50% 40%}}
.bl{{inset:-80px;background-size:cover;background-position:center;filter:blur(46px) brightness(.45) saturate(.8)}}
.gr{{inset:0;background:linear-gradient(180deg,rgba(4,10,30,.8) 0,rgba(4,10,30,.1) 17%,rgba(4,10,30,0) 34%,rgba(4,10,30,.5) 47%,rgba(4,10,30,.93) 62%,rgba(4,10,30,.97) 100%)}}
.fl{{inset:0;background:#fff;opacity:0;animation:flash .28s linear both}}
.top{{left:0;right:0;top:96px;display:flex;justify-content:center}}
.pill{{display:flex;align-items:center;gap:14px;padding:8px 28px 8px 8px;background:rgba(8,21,47,.8);border-radius:60px;box-shadow:inset 0 0 0 2px {GREEN};font-weight:800;font-size:22px;letter-spacing:.16em;white-space:nowrap}}
.pill img{{width:48px;height:48px;border-radius:50%}}
.pill em{{font-style:normal;color:{GREEN}}}
.pr{{left:70px;right:70px;top:180px;display:flex;gap:8px}}
.pr i{{flex:1;height:6px;border-radius:3px;background:rgba(255,255,255,.22);overflow:hidden;position:relative}}
.pr i.ok{{background:#fff}}
.pr i.cur::after{{content:"";position:absolute;inset:0;background:{GREEN};transform-origin:0 50%;animation:dolu linear both;animation-duration:var(--d)}}
.cr{{right:70px;top:200px;font-size:17px;color:rgba(255,255,255,.55);text-align:right;max-width:700px;line-height:1.3}}
.blk{{left:70px;right:70px;bottom:400px;display:flex;flex-direction:column;align-items:flex-start;gap:22px}}
.arm{{display:flex;gap:18px;align-items:center}}
.arm img{{width:112px;height:112px;object-fit:contain;filter:drop-shadow(0 8px 20px rgba(0,0,0,.6))}}
.dt{{display:flex;align-items:center;gap:18px;font-family:Anton;font-size:74px;line-height:1;color:{GREEN};letter-spacing:.02em;transform-origin:0 50%}}
.dt small{{font-family:Inter;font-weight:800;font-size:24px;letter-spacing:.16em;background:{GREEN};color:{INK};padding:7px 14px;border-radius:10px}}
.tt{{font-family:Anton;font-size:var(--fs);line-height:1.02;color:#fff;text-shadow:0 10px 36px rgba(0,0,0,.7);transform-origin:0 100%}}
.dn{{display:inline-block;background:{GREEN};color:{INK};font-weight:800;font-size:40px;line-height:1.2;padding:14px 26px;border-radius:16px;box-shadow:0 14px 40px rgba(34,198,107,.35);transform-origin:0 50%}}
.no{{left:70px;top:236px;font-family:Anton;font-size:40px;color:rgba(255,255,255,.35)}}
"""


def sahne_olay(o, i, n, d, b):
    """d: sahne süresi (sn); b: sahne başından itibaren vuruş zamanları (sn)."""
    ms = lambda t: f"{t * 1000:.0f}ms"
    if o.get("foto"):
        u = img(o["foto"])
        bg = (f'<div class="a bl" style="background-image:url({u})"></div>'
              f'<div class="a ph ust" style="background-image:url({u});background-position:{o.get("konum", "50% 35%")};animation-duration:{ms(d)}"></div>')
    else:   # serbest foto yoksa: takım renkleri + dev soluk arma (görselsiz sahne yok)
        c1, c2 = o.get("renk", ["#c8102e", "#7a0a1c"])
        a0 = CR(o["armalar"][0]) if o.get("armalar") else ""
        bg = (f'<div class="a ph" style="background:radial-gradient(ellipse 90% 60% at 50% 35%,{c1} 0,{c2} 70%,#050b1f 100%);animation-duration:{ms(d)}"></div>'
              + (f'<div class="a" style="left:140px;right:140px;top:330px;height:800px;background:url({a0}) center/contain no-repeat;opacity:.9;filter:drop-shadow(0 30px 60px rgba(0,0,0,.6))"></div>' if a0 else ""))
    pr = "".join(f'<i class="{"ok" if k < i else ("cur" if k == i else "")}"></i>' for k in range(n))
    arm = "".join(f'<img src="{CR(t)}">' for t in o.get("armalar", []) if CR(t)) if o.get("foto") else ""
    L = len(o["baslik"]); fs = 128 if L <= 22 else 112 if L <= 30 else 98 if L <= 40 else 86
    tr = '<small>TÜRKİYE</small>' if o.get("tr") else ""
    dn_t = b[4]
    body = (bg + '<div class="a gr"></div>'
            f'<div class="a top"><div class=pill><img src="{V.LOGO}"><span>FORKAS ARENA <em>· 2026 ALMANAĞI</em></span></div></div>'
            f'<div class="a pr" style="--d:{ms(d)}">{pr}</div>'
            + (f'<div class="a cr">Foto: {esc(o["foto_kaynak"])}</div>' if o.get("foto_kaynak") else "")
            + f'<div class="a blk an" style="animation:sars .3s linear both;animation-delay:{ms(dn_t)}">'
            + (f'<div class="arm an" style="animation:slam .22s both;animation-delay:{ms(b[1])}">{arm}</div>' if arm else "")
            + f'<div class="dt an" style="animation:sol .2s both">{esc(TR(o["tarih"]))}{tr}</div>'
            f'<div class="tt an" style="--fs:{fs}px;animation:slam .2s both;animation-delay:{ms(b[2])}">{esc(TR(o["baslik"]))}</div>'
            f'<div class="dn an" style="animation:din .26s both;animation-delay:{ms(dn_t)}">{esc(o["detay"])}</div>'
            '</div>'
            f'<div class="a fl"></div>'
            f'<div class="a fl" style="background:{GREEN};animation-delay:{ms(dn_t)};animation-duration:.22s;animation-fill-mode:forwards"></div>')
    return f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"


def sahne_giris(s, d, b, fotolar):
    ms = lambda t: f"{t * 1000:.0f}ms"
    # her vuruşta arka plandaki fotoğraf değişir
    bgs = ""
    for k in range(8):
        t0 = b[k]; t1 = b[k + 1] if k + 1 < len(b) else d
        f = fotolar[k % len(fotolar)]
        bgs += (f'<div class="a ph" style="background-image:url({img(f)});filter:grayscale(.3) brightness(.55);opacity:0;'
                f'animation:vis {ms(t1 - t0)} step-end both, kb {ms(d)} linear both;animation-delay:{ms(t0)},0ms"></div>')
    body = (f'<style>@keyframes vis{{0%{{opacity:1}}100%{{opacity:1}}}}</style>' + bgs +
            '<div class="a" style="inset:0;background:radial-gradient(ellipse 80% 50% at 50% 48%,rgba(6,14,40,.55),rgba(6,14,40,.92))"></div>'
            f'<div class="a top"><div class=pill><img src="{V.LOGO}"><span>FORKAS ARENA</span></div></div>'
            f'<div class="a an" style="left:0;right:0;top:560px;text-align:center;font-weight:800;font-size:34px;letter-spacing:.42em;color:{GREEN};animation:sol .2s both">{esc(TR(s.get("ust", "YILIN ÖZETİ")))}</div>'
            f'<div class="a an" style="left:0;right:0;top:620px;text-align:center;font-family:Anton;font-size:330px;line-height:1;animation:slam .22s both;animation-delay:{ms(b[2])}">2026</div>'
            f'<div class="a an" style="left:0;right:0;top:960px;text-align:center;font-family:Anton;font-size:150px;line-height:1;animation:slam .22s both;animation-delay:{ms(b[4])}">ALMANAĞI</div>'
            f'<div class="a an" style="left:0;right:0;top:1150px;text-align:center"><span class=dn style="animation:din .26s both;animation-delay:{ms(b[6])};display:inline-block">{esc(s["alt"])}</span></div>'
            f'<div class="a fl"></div>')
    return f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"


def sahne_kapanis(s, d, b):
    ms = lambda t: f"{t * 1000:.0f}ms"
    body = (f'<div class="a ph" style="background:url({V.T["stad"]}) center/cover;filter:brightness(.45);animation-duration:{ms(d)}"></div>'
            '<div class="a" style="inset:0;background:radial-gradient(ellipse 80% 50% at 50% 45%,rgba(6,14,40,.5),rgba(6,14,40,.95))"></div>'
            f'<div class="a an" style="left:50%;top:520px;width:260px;height:260px;margin-left:-130px;animation:slam .24s both"><img src="{V.LOGO}" style="width:100%;height:100%;border-radius:50%;box-shadow:0 0 0 6px {GREEN},0 20px 60px rgba(0,0,0,.6)"></div>'
            f'<div class="a an" style="left:0;right:0;top:850px;text-align:center;font-family:Anton;font-size:120px;line-height:1.02;animation:slam .22s both;animation-delay:{ms(b[2])}">{esc(TR(s["kapanis"]))}</div>'
            f'<div class="a an" style="left:0;right:0;top:1130px;text-align:center"><span class=dn style="animation:din .26s both;animation-delay:{ms(b[4])};display:inline-block">@forkasarena</span></div>'
            f'<div class="a" style="left:70px;right:70px;top:1290px;text-align:center;font-size:19px;line-height:1.45;color:rgba(255,255,255,.55)">{esc(s["muzik_atif"])}<br>{esc(s.get("foto_atif", ""))}</div>'
            f'<div class="a fl"></div>')
    return f"<!doctype html><html lang=tr><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"


SET_T = "t=>{for(const a of document.getAnimations()){a.pause();a.currentTime=t}}"


def main():
    spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); onizleme = "--onizleme" in sys.argv
    R = V.R; mp3 = str(R / spec["muzik"])
    bt = vuruslar(mp3); per = 8
    ol = spec["olaylar"]; n = len(ol)
    sahneler = []   # (html_fn, bas, son)
    k = 0
    def dilim(k): return bt[k:k + per + 1]
    t0 = bt[0]
    bb = dilim(0); sahneler.append(("giris", None, bb)); k += per
    for i, o in enumerate(ol):
        sahneler.append(("olay", i, dilim(k))); k += per
    sahneler.append(("kapanis", None, dilim(k))); k += per
    son = sahneler[-1][2][0] + 4.5
    print(f"{len(sahneler)} sahne, video {son - t0:.1f} sn (müzik {t0:.2f}. sn'den)")
    fotolar = [o["foto"] for o in ol if o.get("foto")]
    tmp = out.with_suffix(".sessiz.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
        for j, (tur, i, b) in enumerate(sahneler):
            bas = b[0]; bit = son if tur == "kapanis" else b[-1]
            d = bit - bas; br_ = [x - bas for x in b]
            while len(br_) < per + 1: br_.append(d)
            html = {"giris": lambda: sahne_giris(spec, d, br_, fotolar), "olay": lambda: sahne_olay(ol[i], i, n, d, br_),
                    "kapanis": lambda: sahne_kapanis(spec, d, br_)}[tur]()
            html = html.replace("<style>", "<style>" + Hk.CSS0, 1)   # Anton/Inter yazı tipleri + temel stil
            pg.set_content(html); pg.wait_for_timeout(400)
            # sahnenin kare sayısı: mutlak zaman ızgarasına hizalı (kayma birikmesin)
            f0 = round((bas - t0) * FPS); f1 = round((bit - t0) * FPS)
            adim = [f0] if onizleme else range(f0, f1)
            if onizleme:
                for q, tt in enumerate((0.05, br_[2] + .3, br_[4] + .4)):
                    pg.evaluate(SET_T, tt * 1000); pg.screenshot(path=str(out.parent / f"onizleme-{j:02d}-{q}.jpg"), type="jpeg", quality=85)
                continue
            for f in adim:
                pg.evaluate(SET_T, (f / FPS - (bas - t0)) * 1000)
                ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
            print(f"  sahne {j + 1}/{len(sahneler)} {tur} {d:.2f} sn", flush=True)
        br.close()
    ff.stdin.close(); ff.wait()
    if onizleme: return
    dur = son - t0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", mp3,
                    "-filter_complex", f"[1:a]afade=t=out:st={dur - 2.5:.2f}:d=2.5[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    tmp.unlink()
    print(out, f"{dur:.1f} sn")


if __name__ == "__main__":
    main()
