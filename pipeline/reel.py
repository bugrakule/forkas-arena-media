"""Hikâye görsellerinden (1080x1920 JPEG) Reel üretir.

Kullanım:
  python3 pipeline/reel.py <reel.json> <cikti_klasoru>

reel.json:
  {"seri": "Günün Özeti", "tarih": "8 Aralık 2026", "alt": "Bugün sayfamızdan",
   "slaytlar": ["posts/.../01.jpg", ...], "kapanis": "Yarın 10.00'da Günün Menüsü"}

Çıktı: <klasor>/reel.mp4 (H.264, 30 fps, sessiz), <klasor>/kapak.jpg ve açılış/kapanış kartları.
"""
import json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(__file__))
import render as R

FPS, SLIDE, INTRO, OUTRO, FADE = 30, 3.6, 2.6, 2.4, 0.45


def kartlar(cfg, out):
    spec = {"slides": [
        {"name": "00-acilis", "type": "story", "sport": cfg.get("sport", "futbol"), "tag": cfg["tarih"],
         "kicker": cfg.get("alt", "Forkas Arena"), "title": cfg["seri"],
         "number": str(cfg.get("sayi", len(cfg["slaytlar"]))), "text": cfg.get("aciklama", ""),
         "points": cfg.get("basliklar", [])[:4]},
        {"name": "99-kapanis", "type": "story", "sport": cfg.get("sport", "futbol"), "tag": "Forkas Arena",
         "kicker": "Takipte kal", "title": cfg.get("kapanis", "Yarın yine buradayız"),
         "text": "@forkasarena",
         "info": cfg.get("kapanis_info", [["Her sabah", "Günün Menüsü"], ["Gün boyu", "Gündem hikâyeleri"], ["Her akşam", "Günün Özeti"]])}]}
    p = os.path.join(out, "kartlar.json")
    json.dump(spec, open(p, "w"), ensure_ascii=False, indent=1)
    R.render(p, out)
    return os.path.join(out, "00-acilis.jpg"), os.path.join(out, "99-kapanis.jpg")


def klip(img, sure, dst, zoom=True):
    n = int(round(sure * FPS))
    z = f"zoompan=z='1+0.035*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS}" if zoom \
        else f"zoompan=z=1:d={n}:s=1080x1920:fps={FPS}"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", img, "-frames:v", str(n),
                    "-vf", f"scale=2160:3840,{z},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", dst], check=True)


def birlestir(klipler, sureler, dst):
    args = ["ffmpeg", "-y", "-v", "error"]
    for k in klipler:
        args += ["-i", k]
    f, prev, t = [], "0:v", 0.0
    for i in range(1, len(klipler)):
        t += sureler[i - 1] - FADE
        lbl = f"v{i}"
        f.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FADE}:offset={t:.3f}[{lbl}]")
        prev = lbl
    args += ["-filter_complex", ";".join(f), "-map", f"[{prev}]", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", dst]
    subprocess.run(args, check=True)


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    os.makedirs(out, exist_ok=True)
    ac, ka = kartlar(cfg, out)
    imgs = [ac] + cfg["slaytlar"] + [ka]
    sureler = [INTRO] + [SLIDE] * len(cfg["slaytlar"]) + [OUTRO]
    with tempfile.TemporaryDirectory() as td:
        klipler = []
        for i, (im, s) in enumerate(zip(imgs, sureler)):
            k = os.path.join(td, f"{i:02d}.mp4")
            klip(im, s, k, zoom=0 < i < len(imgs) - 1)
            klipler.append(k)
        birlestir(klipler, sureler, os.path.join(out, "reel.mp4"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ac, "-q:v", "2", os.path.join(out, "kapak.jpg")], check=True)
    print(os.path.join(out, "reel.mp4"), round(sum(sureler) - FADE * (len(sureler) - 1), 1), "sn")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
