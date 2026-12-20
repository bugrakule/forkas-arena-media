"""Tanıtım hikâyesinin animasyonlu sürümü (Buğra, 20 Ara). render.py'deki sayfayı CSS animasyonlarıyla oynatır,
her kareyi Playwright'la yakalar, ffmpeg ile 30 fps MP4 yapar (müziksiz; müzik Reklam Yöneticisi'nde eklenir).
Kullanım: python3 posts/reklam/tanitim-1/anim.py"""
import importlib.util, pathlib, subprocess, tempfile
D = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tanitim_render", D / "render.py"); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
from playwright.sync_api import sync_playwright

FPS, SURE = 30, 10.0
G = "#22c66b"
A = f"""
@keyframes up{{from{{opacity:0;transform:translateY(46px)}}to{{opacity:1;transform:none}}}}
@keyframes rt{{from{{opacity:0;transform:translateX(-60px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(70px) scale(.86)}}70%{{opacity:1;transform:translateY(-6px) scale(1.015)}}100%{{opacity:1;transform:none}}}}
@keyframes ln{{from{{opacity:0;clip-path:inset(0 100% 0 0)}}to{{opacity:1;clip-path:inset(0 0 0 0)}}}}
@keyframes bgz{{from{{transform:scale(1.12)}}to{{transform:scale(1)}}}}
@keyframes spot{{0%,100%{{transform:none;box-shadow:0 22px 44px rgba(0,0,0,.5),0 0 0 3px rgba(255,255,255,.85)}}
 40%,60%{{transform:translateY(-14px) scale(1.05);box-shadow:0 30px 60px rgba(0,0,0,.6),0 0 0 6px {G},0 0 60px rgba(34,198,107,.6)}}}}
@keyframes pulse{{0%,100%{{box-shadow:0 0 30px rgba(34,198,107,.25);transform:scale(1)}}50%{{box-shadow:0 0 70px rgba(34,198,107,.7);transform:scale(1.045)}}}}
.bg{{animation:bgz 10s cubic-bezier(.2,.6,.3,1) both}}
.hd{{animation:up .6s cubic-bezier(.2,.8,.2,1) .05s both}}
.kick{{animation:rt .6s cubic-bezier(.2,.8,.2,1) .3s both}}
.ttl .w{{display:inline-block;animation:up .7s cubic-bezier(.2,.9,.2,1) both}}.ttl .w1{{animation-delay:.5s}}.ttl .w2{{animation-delay:.72s}}
.sb{{animation:ln .6s ease-out both}}.sb.s1{{animation-delay:1.25s}}.sb.s2{{animation-delay:2.45s}}
.g .c{{animation:pop .75s cubic-bezier(.2,.8,.2,1) both}}
.g1 .c:nth-child(1){{animation-delay:1.4s}}.g1 .c:nth-child(2){{animation-delay:1.6s}}.g1 .c:nth-child(3){{animation-delay:1.8s}}
.g2 .c:nth-child(1){{animation-delay:2.6s}}.g2 .c:nth-child(2){{animation-delay:2.85s}}.g2 .c:nth-child(3){{animation-delay:3.05s}}
.tk span{{animation:pop .7s cubic-bezier(.2,.8,.2,1) 3.5s both,pulse 1.6s ease-in-out 4.4s infinite}}
.ey{{animation:up .6s ease-out 3.8s both}}
.im{{animation:spot .9s ease-in-out both;animation-play-state:paused}}
.g1 .c:nth-child(1) .im{{animation-delay:4.5s}}.g1 .c:nth-child(2) .im{{animation-delay:5.1s}}.g1 .c:nth-child(3) .im{{animation-delay:5.7s}}
.g2 .c:nth-child(1) .im{{animation-delay:6.4s}}.g2 .c:nth-child(2) .im{{animation-delay:7.1s}}.g2 .c:nth-child(3) .im{{animation-delay:7.8s}}
"""
html = (M.html.replace("</style>", A + "</style>", 1)
        .replace('SPORUN <em>MERKEZİ</em>', '<span class="w w1">SPORUN</span> <em class="w w2">MERKEZİ</em>')
        .replace('<div class="a sb" style="top:430px">', '<div class="a sb s1" style="top:430px">')
        .replace('<div class="a sb" style="top:1062px">', '<div class="a sb s2" style="top:1062px">')
        .replace('<div class="a g" style="top:484px">', '<div class="a g g1" style="top:484px">'))
assert html.count(' w1') and html.count(' s2') and html.count(' g1')

out = D / "01-tanitim-animasyon.mp4"
with tempfile.TemporaryDirectory() as td, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": M.Hk.W, "height": M.Hk.H})
    pg.set_content(html); pg.wait_for_timeout(600)
    n = int(SURE * FPS)
    for i in range(n):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={i * 1000 / FPS:.3f}}})")
        pg.screenshot(path=f"{td}/{i:04d}.jpg", type="jpeg", quality=93)
    b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{td}/%04d.jpg", "-c:v", "libx264",
                    "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
print(out)
