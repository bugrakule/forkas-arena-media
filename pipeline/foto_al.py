"""Telifsiz fotoğraf indirici (Wikimedia Commons) — Buğra, 15 Ara: "görsel kullanımını atlama".
Kullanım:
  python3 pipeline/foto_al.py ara "Parken Stadium"                → dosya adları (arama meşgulse kategori dene)
  python3 pipeline/foto_al.py kategori "Category:Telia Parken"     → kategori üyeleri
  python3 pipeline/foto_al.py al "File:Copenhagen Parken Stadium 1.jpg" parken-gece.jpg
      → brand/foto/parken-gece.jpg (3840px ya da orijinal) + brand/foto/parken-gece.json {lisans, sahibi, kaynak, foto_kaynak}
Commons sık sık 429 / "too busy" döner: dürüst bir User-Agent ile, artan beklemeyle yeniden dener. Tarayıcı taklidi YOK.
Lisans CC0 / CC BY / CC BY-SA / Public domain değilse dosya kaydedilmez."""
import hashlib, json, pathlib, re, sys, time, urllib.parse, urllib.request

UA = "ForkasArenaBot/1.0 (https://www.instagram.com/forkasarena/; sports media, low-volume image fetch)"
API = "https://commons.wikimedia.org/w/api.php"
OUT = pathlib.Path(__file__).resolve().parents[1] / "brand" / "foto"
OK_LIC = re.compile(r"^(CC0|CC BY(-SA)? [0-9.]+|Public domain|PD)", re.I)


def get(url, tries=int(__import__("os").environ.get("FOTO_DENEME", 7)), raw=False):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                b = r.read()
            if raw: return b
            d = json.loads(b)
            if "error" in d and "busy" in d["error"].get("code", ""): raise RuntimeError("busy")
            return d
        except Exception as e:  # 429, busy, ağ
            w = 8 * (i + 1); print(f"  bekle {w}s ({e})", file=sys.stderr); time.sleep(w)
    raise SystemExit("Commons yanıt vermedi")


def api(**q):
    q.update(format="json"); return get(API + "?" + urllib.parse.urlencode(q))


def ara(s):
    for x in api(action="query", list="search", srsearch=s, srnamespace=6, srlimit=20)["query"]["search"]: print(x["title"])


def kategori(c):
    for x in api(action="query", list="categorymembers", cmtitle=c, cmlimit=100)["query"]["categorymembers"]: print(x["title"])


def al(title, ad, w=3840):  # 18 Ara: netlik için 3840 (Commons yalnız standart önizleme boyları verir: 1280/1920/3840; orijinalden büyük istenmez)
    p = next(iter(api(action="query", prop="imageinfo", iiprop="extmetadata|url|size", titles=title)["query"]["pages"].values()))
    m = p["imageinfo"][0]["extmetadata"]; v = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
    lic, sahip = v("LicenseShortName"), v("Artist") or v("Credit")
    if not OK_LIC.match(lic): raise SystemExit(f"lisans uygun değil: {lic}")
    n = title.split(":", 1)[1].replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest()
    ow = p["imageinfo"][0].get("width", 0); w = int(w)
    if ow and ow < 2500: print(f"  UYARI: orijinal yalnız {ow}px genişlik — mümkünse daha büyük bir fotoğraf seç", file=sys.stderr)
    b = b"" if ow and w >= ow else get(f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}/{w}px-{urllib.parse.quote(n)}", raw=True)
    if b[:2] != b"\xff\xd8": b = get(p["imageinfo"][0]["url"], raw=True)  # küçük dosyada thumb yok → asıl dosya
    OUT.mkdir(parents=True, exist_ok=True); (OUT / ad).write_bytes(b)
    meta = {"dosya": ad, "baslik": title, "lisans": lic, "sahibi": sahip, "kaynak": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
            "foto_kaynak": f"{sahip} / Wikimedia Commons, {lic}"}
    (OUT / (pathlib.Path(ad).stem + ".json")).write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    k, *a = sys.argv[1:]
    {"ara": ara, "kategori": kategori, "al": al}[k](*a)
