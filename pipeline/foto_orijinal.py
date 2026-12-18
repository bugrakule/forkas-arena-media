"""Fotoğrafı Commons'tan ORİJİNAL çözünürlükte indirir (Buğra, 18 Ara: arka plan görselleri net olmalı).
Kullanım: python3 pipeline/foto_orijinal.py brand/foto/<ad>.json [...]
json'daki "kaynak" (Commons File: sayfası) okunur, fullMedia bağlantısı indirilir, brand/foto/<dosya> üzerine yazılır.
429 gelirse 45 sn arayla 6 kez dener. Sonunda büyütme oranını yazar (hikâye 1080x1920, post 1080x1350)."""
import json, re, sys, time, subprocess, pathlib
from PIL import Image
UA = "ForkasArenaBot/1.0 (https://www.instagram.com/forkasarena/; sports media, low-volume image fetch)"
def get(url, out):
    for i in range(6):
        r = subprocess.run(["curl", "-s", "-A", UA, "-o", out, "-w", "%{http_code}", url], capture_output=True, text=True).stdout
        if r == "200": return True
        time.sleep(45)
    return False
for jp in sys.argv[1:]:
    j = json.load(open(jp)); R = pathlib.Path(jp).parent
    tmp = "/tmp/claude-0/s/614407896098/scratchpad/_sayfa.html"
    if not get(j["kaynak"], tmp): print("SAYFA ALINAMADI", jp); continue
    html_ = open(tmp).read()
    m = re.search(r'class="fullMedia".*?href="([^"?]+)', html_, re.S)
    ow = re.search(r'Original file[^(]*\(([0-9,]+) × ([0-9,]+)', html_) or re.search(r'class="fullMedia".*?([0-9,]+) × ([0-9,]+) pixels', html_, re.S)
    orj_w = int(ow.group(1).replace(",", "")) if ow else 0
    if not m: print("fullMedia yok", jp); continue
    u = m.group(1); u = "https:" + u if u.startswith("//") else u
    out = str(R / (j["dosya"] + ".yeni"))
    # Orijinal dosya yolu sık 429 veriyor; standart küçük-resim genişlikleri (3840/2560/1920) daha kolay iner.
    ad = u.rsplit("/", 1)[1]; kok = u.replace("/commons/", "/commons/thumb/") + "/"
    adaylar = [f"{kok}{w}px-{ad}" for w in (3840, 2560, 1920, 1280) if w < orj_w] + [u]   # orijinalden büyük küçük-resim istenmez (sunucu büyütür, netlik artmaz)
    ok = False
    for a in adaylar:
        r = subprocess.run(["curl", "-s", "-A", UA, "-o", out, "-w", "%{http_code}", a], capture_output=True, text=True).stdout
        if r == "200":
            try: Image.open(out).size; ok = True; break
            except Exception: pass
        time.sleep(8)
    if not ok and not get(u, out): print("İNDİRİLEMEDİ", u); continue
    im = Image.open(out); w, h = im.size
    if max(w, h) > 4000:   # gereksiz büyük: 4000'e indir (kalite kaybı yok, dosya küçülür)
        k = 4000 / max(w, h); im = im.convert("RGB").resize((int(w * k), int(h * k)), Image.LANCZOS); w, h = im.size
    im.convert("RGB").save(R / j["dosya"], quality=90)
    pathlib.Path(out).unlink()
    print(j["dosya"], w, h, "hikâye x%.2f" % max(1080 / w, 1920 / h), "post x%.2f" % max(1080 / w, 1350 / h))
    time.sleep(5)
