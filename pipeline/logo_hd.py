#!/usr/bin/env python3
"""Yüksek çözünürlüklü kulüp armaları (Buğra, 19 Ara: "her görselimiz her postta ve hikâyede olabildiği kadar kaliteli olmalı").
lib/ armaları 139x181 px; hikâyede 200–720 px'e büyütülünce bulanıklaşıyordu. Kaynak: football-logos.cc (700x700 şeffaf PNG).
Dosya brand/logos/hd/<lib adı>.png olarak yazılır; render.py logo_uri hd/ sürümünü otomatik tercih eder.

  python3 pipeline/logo_hd.py turk                      → Türk kulüpleri (TABLO)
  python3 pipeline/logo_hd.py tumu                      → TABLO'daki tüm kulüpler
  python3 pipeline/logo_hd.py oto                       → lib/ kulüplerini ülke sayfalarıyla otomatik eşleştirip indir (eşleşme: gereksiz ekler atıldıktan sonra kelimeler birebir aynı)
  python3 pipeline/logo_hd.py <kategori> <slug> <ad>   → tek arma (ör. england liverpool liverpool-fc)
Kategori/slug: https://football-logos.cc/<kategori>/<slug>/  · Dürüst User-Agent; tarayıcı taklidi YOK.
"""
import pathlib, re, sys, time, urllib.request

R = pathlib.Path(__file__).resolve().parents[1]
HD = R / "brand" / "logos" / "hd"
UA = "ForkasArenaBot/1.0 (https://www.instagram.com/forkasarena/; sports media, low-volume image fetch)"
TABLO = {  # lib adı: (kategori, slug)
    "galatasaray": ("turkey", "galatasaray"), "fenerbahce": ("turkey", "fenerbahce"), "besiktas-jk": ("turkey", "besiktas"),
    "trabzonspor": ("turkey", "trabzonspor"), "basaksehir-fk": ("turkey", "basaksehir"), "konyaspor": ("turkey", "konyaspor"),
    "eyupspor": ("turkey", "eyupspor"), "alanyaspor": ("turkey", "alanyaspor"), "kasimpasa": ("turkey", "kasimpasa"),
    "caykur-rizespor": ("turkey", "rizespor"), "kocaelispor": ("turkey", "kocaelispor"), "erzurumspor-fk": ("turkey", "erzurumspor"),
    "samsunspor": ("turkey", "samsunspor"), "goztepe": ("turkey", "goztepe-izmir"), "gaziantep-fk": ("turkey", "gaziantep"),
    "genclerbirligi-ankara": ("turkey", "genclerbirligi"), "antalyaspor": ("turkey", "antalyaspor"), "kayserispor": ("turkey", "kayserispor"),
    "fatih-karagumruk": ("turkey", "fatih-karagumruk"), "sivasspor": ("turkey", "sivasspor"), "hatayspor": ("turkey", "hatayspor"),
    "bodrum-fk": ("turkey", "bodrum-fk"), "sakaryaspor": ("turkey", "sakaryaspor"), "pendikspor": ("turkey", "pendikspor"),
    # Avrupa (19 Ara): otomatik eşleşmeyen büyük kulüpler — elle doğrulanmış slug'lar
    "inter-milan": ("italy", "inter"), "bayern-munich": ("germany", "bayern-munchen"), "atalanta-bc": ("italy", "atalanta"),
    "acf-fiorentina": ("italy", "fiorentina"), "genoa-cfc": ("italy", "genoa"), "parma-calcio-1913": ("italy", "parma"),
    "athletic-bilbao": ("spain", "athletic-club"), "atl-tico-de-madrid": ("spain", "atletico-madrid"), "real-betis-balompi": ("spain", "real-betis"),
    "rcd-espanyol-barcelona": ("spain", "espanyol"), "celta-de-vigo": ("spain", "celta"), "m-laga-cf": ("spain", "malaga"),
    "racing-santander": ("spain", "racing"), "deportivo-a-coru-a": ("spain", "deportivo-la-coruna"),
    "newcastle-united": ("england", "newcastle"), "brighton-hove-albion": ("england", "brighton"), "ipswich-town": ("england", "ipswich"),
    "olympique-lyon": ("france", "lyon"), "olympique-marseille": ("france", "marseille"), "stade-rennais-fc": ("france", "rennes"),
    "stade-brestois-29": ("france", "brest"), "aj-auxerre": ("france", "auxerre"), "angers-sco": ("france", "angers"), "estac-troyes": ("france", "troyes"),
    "ajax-amsterdam": ("netherlands", "ajax"), "psv-eindhoven": ("netherlands", "psv"), "feyenoord-rotterdam": ("netherlands", "feyenoord"),
    "fc-twente-enschede": ("netherlands", "twente"), "willem-ii-tilburg": ("netherlands", "willem-ii"), "sc-cambuur-leeuwarden": ("netherlands", "sc-cambuur"),
    "vit-ria-guimar-es-sc": ("portugal", "vitoria-de-guimaraes"), "gd-estoril-praia": ("portugal", "estoril"), "fc-famalic-o": ("portugal", "famalicao"),
    "cf-estrela-amadora": ("portugal", "estrela-da-amadora"), "cd-nacional": ("portugal", "nacional-da-madeira"), "cs-mar-timo": ("portugal", "maritimo"),
    "acad-mico-viseu-fc": ("portugal", "academico-de-viseu"), "sc-paderborn-07": ("germany", "paderborn"), "sv-07-elversberg": ("germany", "sv-elversberg"),
    "olympiacos-piraeus": ("greece", "olympiacos"), "paok-thessaloniki": ("greece", "paok"), "ae-kifisia": ("greece", "kifisia"),
    "asteras-aktor": ("greece", "asteras"), "atromitos-athens": ("greece", "atromitos"), "ofi-crete": ("greece", "ofi"), "volos-nfc": ("greece", "volos"),
}


def get(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read()
        except Exception as e:
            print(f"  bekle {5 * (i + 1)}s ({e})", file=sys.stderr); time.sleep(5 * (i + 1))
    raise SystemExit(f"indirilemedi: {url}")


def al(kat, slug, ad):
    t = get(f"https://football-logos.cc/{kat}/{slug}/").decode("utf-8", "replace")
    m = re.search(rf"https://assets\.football-logos\.cc/logos/{re.escape(kat)}/700x700/{re.escape(slug)}\.[0-9a-f]+\.png", t)
    if not m: raise SystemExit(f"700x700 bağlantısı yok: {kat}/{slug}")
    b = get(m.group(0))
    if b[:8] != b"\x89PNG\r\n\x1a\n": raise SystemExit(f"PNG değil: {m.group(0)}")
    HD.mkdir(parents=True, exist_ok=True); (HD / f"{ad}.png").write_bytes(b)
    print(f"{ad}.png ← {m.group(0)} ({len(b) // 1024} KB)")


ULKE = ["england", "spain", "italy", "germany", "france", "portugal", "netherlands", "greece", "switzerland", "sweden", "turkey"]
EK = {"fc", "ac", "afc", "cf", "sc", "ssc", "as", "ss", "us", "cd", "rc", "ud", "sv", "vfb", "vfl", "tsg", "fsv", "sl", "sk", "ogc", "losc", "rcd", "ca", "sd", "club", "de", "1", "04", "05", "1899", "1846", "1907", "1909", "calcio", "hotspur", "albion", "and", "jk", "fk", "football"}
def _k(x): return frozenset(t for t in x.split("-") if t not in EK)


def oto():
    lib = sorted(f[:-4] for f in (R / "brand" / "logos" / "lib").glob("*.png") for f in [f.name])
    lib = [n for n in lib if not (HD / f"{n}.png").exists() and n != "amed-sk"]   # Amedspor içeriği yok (PRENSİPLER)
    bul = {}
    for u in ULKE:
        t = get(f"https://football-logos.cc/{u}/").decode("utf-8", "replace")
        sl = sorted(set(re.findall(rf'href="/{u}/([a-z0-9-]+)/"', t)))
        idx = {}
        for x in sl: idx.setdefault(_k(x), []).append(x)
        for n in lib:
            m = idx.get(_k(n))
            if m and len(m) == 1 and n not in bul: bul[n] = (u, m[0])
        time.sleep(1)
    print(f"{len(bul)}/{len(lib)} eşleşti")
    for n, (u, x) in bul.items():
        try: al(u, x, n)
        except SystemExit as e: print("  ATLANDI:", e)
        time.sleep(.5)
    print("EŞLEŞMEYEN:", " ".join(n for n in lib if n not in bul))


if __name__ == "__main__":
    if sys.argv[1:] == ["oto"]: oto(); sys.exit()
    a = sys.argv[1:]
    if a and a[0] in ("turk", "tumu"):
        for ad, (k, s) in TABLO.items():
            if a[0] == "turk" and k != "turkey": continue
            try: al(k, s, ad)
            except SystemExit as e: print("  ATLANDI:", e)
            time.sleep(1)
    elif len(a) == 3: al(*a)
    else: print(__doc__)
