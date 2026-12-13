"""Forkas Arena v4 — malzeme/yüzey dokuları (gerçek fotoğraf yok; prosedürel, fotoğrafik görünümlü).
Çıktı: brand/doku/*.jpg|png  — tasarım sayfaları bunları katman olarak kullanır."""
import pathlib, numpy as np, cv2

OUT = pathlib.Path(__file__).resolve().parents[2] / "brand" / "doku"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1350
rng = np.random.default_rng(7)


def noise(h, w, scale, oct=4, seed=0):
    """Çok oktavlı değer gürültüsü (0..1)."""
    r = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        s = max(1, int(scale / (2 ** o)))
        small = r.random((h // s + 2, w // s + 2)).astype(np.float32)
        acc += amp * cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)[:h, :w]
        tot += amp; amp *= .5
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)


def grain(img, amt=10, seed=1):
    g = np.random.default_rng(seed).normal(0, amt, img.shape[:2]).astype(np.float32)
    return np.clip(img + g[..., None], 0, 255)


def radial(h, w, cx, cy, rx, ry):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
    return np.clip(1 - d, 0, 1)


def save(name, img, q=90):
    cv2.imwrite(str(OUT / name), cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR),
                [cv2.IMWRITE_JPEG_QUALITY, q])


# ---------- 1) Gece stadyumu: lacivert, projektör ışıkları, tribün, perspektif çim ----------
def stadyum(name, seed=3, pitch_top=880):
    """Alan derinliği olan gece stadyumu: geniş yumuşak huzme, bulanık tribün + bokeh, perspektif çim."""
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = (y / H)[..., None]
    base = np.array([4, 10, 28], np.float32) * (1 - t) + np.array([10, 28, 78], np.float32) * t
    # hacimsel ışık: 3 geniş, bulanık koni (sağ üst projektörden)
    L = np.zeros((H, W), np.float32)
    cx, cy = 900, 60
    for ang, wd, st in ((1.95, .10, 1.0), (2.25, .07, .7), (1.70, .06, .55)):
        a = np.arctan2(y - cy, x - cx)
        cone = np.exp(-((a - ang) / wd) ** 2) * np.clip(1 - np.hypot(x - cx, y - cy) / 1500, 0, 1) ** 1.3
        L += cone * st
    L = cv2.GaussianBlur(L, (0, 0), 14)
    haze = noise(H, W, 220, 5, seed) * .6 + .4
    base += (L * haze)[..., None] * np.array([70, 110, 200]) * .9
    bloom = radial(H, W, cx, cy, 520, 480) ** 2.6
    base += bloom[..., None] * np.array([120, 160, 240]) * 1.1
    base += (radial(H, W, cx, cy, 60, 60) ** 1.5)[..., None] * np.array([255, 252, 240]) * 2.2
    base += (radial(H, W, 120, 20, 420, 380) ** 2.8)[..., None] * np.array([60, 90, 170]) * .8
    # tribün: derinlikte bulanık katlar + bokeh
    st0, st1 = pitch_top - 230, pitch_top
    stand = np.zeros((H, W, 3), np.float32)
    rows = np.sin((y - st0) / 7.5) * .5 + .5
    stand[:] = np.array([12, 22, 52]) * (0.7 + .5 * rows[..., None]) * (0.6 + .8 * noise(H, W, 30, 3, seed + 2)[..., None])
    bok = np.zeros((H, W), np.float32)
    for _ in range(900):
        px, py = r.integers(0, W), r.integers(st0, st1)
        cv2.circle(bok, (int(px), int(py)), int(r.integers(1, 5)), float(r.uniform(.3, 1)), -1, cv2.LINE_AA)
    bok = cv2.GaussianBlur(bok, (0, 0), 2.2)
    stand += bok[..., None] * np.array([170, 190, 255]) * .55
    stand += (L * haze)[..., None] * np.array([60, 90, 170]) * .6
    stand = cv2.GaussianBlur(stand, (0, 0), 2.5)
    fade = np.clip((y - st0) / 60, 0, 1) * (y < st1)
    base = base * (1 - fade[..., None]) + stand * fade[..., None]
    # çatı saçağı silüeti
    base[st0 - 14:st0, :] *= .35
    # perspektif çim (kaybolma noktası yukarıda)
    vy = pitch_top - 900
    pit = (y >= pitch_top)
    dz = np.clip((y - vy) / (H - vy), 1e-3, 1)
    wx = (x - W / 2) / dz
    depth = 1 / dz
    stripes = np.where((np.floor(depth * 6.0) % 2) == 0, 1.0, .84)
    blades = noise(H, W, 5, 2, seed + 4) * .22 + .78
    grass = np.array([20, 82, 48], np.float32) * (stripes * blades)[..., None]
    grass *= (.35 + 1.0 * (radial(H, W, W * .62, pitch_top - 40, 1000, 520) ** 1.1))[..., None]
    gl = np.zeros((H, W), np.float32)
    cv2.line(gl, (0, pitch_top + 40), (W, pitch_top + 34), 1, 3, cv2.LINE_AA)
    cv2.line(gl, (W // 2 + 40, pitch_top + 36), (W // 2 + 260, H), 1, 5, cv2.LINE_AA)
    cv2.ellipse(gl, (W // 2 + 120, pitch_top + 220), (420, 120), -2, 0, 360, 1, 5, cv2.LINE_AA)
    gl *= pit
    grass += gl[..., None] * np.array([190, 215, 205]) * .6
    near_blur = cv2.GaussianBlur(grass, (0, 0), 3)
    k = np.clip((y - pitch_top) / (H - pitch_top), 0, 1)[..., None] ** 1.5
    grass = grass * (1 - k) + near_blur * k
    base = np.where(pit[..., None], grass, base)
    vig = radial(H, W, W * .55, H * .42, W * 1.05, H * .85) ** .55
    base *= (.3 + .7 * vig)[..., None]
    save(name, grain(base, 7, seed))


# ---------- 2) Lacivert yayın paneli yüzeyi: fırçalanmış metal + ışık süpürmesi ----------
def yayin(name, seed=11):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    n = cv2.GaussianBlur(np.random.default_rng(seed).random((H, W)).astype(np.float32), (0, 0), sigmaX=40, sigmaY=.6)
    n = (n - n.min()) / (n.max() - n.min())
    base = np.array([10, 26, 72], np.float32) * (0.85 + .3 * n[..., None])
    sweep = np.exp(-(((x * .55 + y) - 900) / 260) ** 2)
    base += sweep[..., None] * np.array([40, 70, 150]) * .55
    base += (radial(H, W, 980, 80, 700, 600) ** 2)[..., None] * np.array([60, 100, 190]) * .6
    # diyagonal ince hız çizgileri
    sp = ((np.sin((x - y * .45) / 3.2) > .985) * noise(H, W, 120, 2, seed)).astype(np.float32)
    base += sp[..., None] * np.array([90, 130, 220]) * .25
    vig = radial(H, W, W * .45, H * .45, W, H * .85) ** .5
    base *= (.45 + .55 * vig)[..., None]
    save(name, grain(base, 6, seed))


# ---------- 3) Kaplamasız beyaz dergi kâğıdı ----------
def kagit_beyaz(name, seed=21):
    fib = noise(H, W, 3, 2, seed) * .5 + noise(H, W, 40, 3, seed + 1) * .5
    streak = cv2.GaussianBlur(np.random.default_rng(seed).random((H, W)).astype(np.float32), (0, 0), sigmaX=18, sigmaY=.5)
    streak = (streak - streak.min()) / (streak.max() - streak.min())
    v = 246 + (fib - .5) * 9 + (streak - .5) * 5
    img = np.stack([v, v - 1.5, v - 5], -1)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    img *= (1 - .06 * (1 - radial(H, W, W * .4, H * .35, W * 1.1, H)))[..., None]
    save(name, grain(img, 3.5, seed), 92)


# ---------- 4) Arşiv yeşili: eskimiş kâğıt + baskı yeşili mürekkep ----------
def arsiv_yesil(name, seed=31):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    blot = noise(H, W, 180, 5, seed)
    fib = noise(H, W, 3, 2, seed + 2)
    base = np.array([10, 74, 46], np.float32) * (0.72 + .45 * blot[..., None]) + (fib[..., None] - .5) * 14
    # mürekkep yoğunluk dalgalanması ve lekeler
    stains = (noise(H, W, 90, 3, seed + 5) > .72).astype(np.float32)
    stains = cv2.GaussianBlur(stains, (0, 0), 6)
    base *= (1 - .25 * stains)[..., None]
    # kenar yanığı
    edge = radial(H, W, W / 2, H / 2, W * .78, H * .78) ** .35
    base *= (.4 + .6 * edge)[..., None]
    # ışık: üst-sol pencereden süzülen
    base += (radial(H, W, 220, 160, 900, 760) ** 2.4)[..., None] * np.array([70, 110, 60]) * .5
    save(name, grain(base, 8, seed))


# ---------- 5) Gazete kupürü (RGBA): sararmış kâğıt, sütunlar, yırtık kenar ----------
def kupur(name, w=760, h=980, seed=41):
    r = np.random.default_rng(seed)
    pap = noise(h, w, 60, 4, seed) * .6 + noise(h, w, 3, 2, seed + 1) * .4
    img = np.stack([228 + pap * 22, 214 + pap * 20, 180 + pap * 22], -1).astype(np.float32)
    ink = np.zeros((h, w), np.float32)
    # başlık bloğu + 3 sütun "metin dokusu" (okunmayan satır çubukları)
    cv2.rectangle(ink, (48, 54), (w - 48, 60), 1, -1)
    cv2.rectangle(ink, (48, 68), (w - 48, 70), 1, -1)
    for k in range(3):
        cv2.rectangle(ink, (48, 96 + k * 46), (48 + int(r.integers(380, w - 120)), 130 + k * 46), .9, -1)
    cw = (w - 96 - 40) // 3
    for c in range(3):
        x0 = 48 + c * (cw + 20)
        yy = 270
        while yy < h - 60:
            if r.random() < .06: yy += 18; continue
            ln = cw if r.random() > .12 else int(cw * r.uniform(.3, .9))
            cv2.rectangle(ink, (x0, yy), (x0 + ln, yy + 7), .75, -1)
            yy += 15
    # fotoğraf yeri: yarı ton nokta tarama (stadyum siluet)
    ph = noise(160, cw * 2 + 20, 30, 3, seed + 9)
    yy0, xx0 = 300, 48
    for i in range(0, 160, 6):
        for j in range(0, cw * 2 + 20, 6):
            rad = (1 - ph[i, j]) * 3.2
            cv2.circle(ink, (xx0 + j, yy0 + i), max(0, int(rad)), 1, -1, cv2.LINE_AA)
    ink[300:460, 48:48 + cw * 2 + 20] = np.maximum(ink[300:460, 48:48 + cw * 2 + 20], 0)
    ink = cv2.GaussianBlur(ink, (0, 0), .7) * (noise(h, w, 8, 2, seed + 3) * .5 + .5)
    img = img * (1 - ink[..., None] * .82) + ink[..., None] * np.array([40, 36, 30]) * .82
    # yırtık kenar alfa
    a = np.ones((h, w), np.float32)
    edge = noise(h, w, 4, 3, seed + 6)
    m = 14
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a = np.clip((dist - edge * m) / 3, 0, 1)
    img *= (1 - .18 * (1 - np.clip(dist / 60, 0, 1)))[..., None]
    rgba = np.dstack([np.clip(img, 0, 255), a * 255]).astype(np.uint8)
    cv2.imwrite(str(OUT / name), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))


# ---------- 6) Kale filesi (RGBA): perspektifli ağ, yumuşak ışık ----------
def file(name, w=1080, h=1350, seed=51, col=(245, 245, 240)):
    m = np.zeros((h, w), np.float32)
    s = 46
    for i in range(-h, w + h, s):
        cv2.line(m, (i, 0), (i - h // 2, h), 1, 3, cv2.LINE_AA)
        cv2.line(m, (i, 0), (i + h // 2, h), 1, 3, cv2.LINE_AA)
    # sarkma: dikey sinüs bozulma
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    mapx = xx + 14 * np.sin(yy / 140)
    mapy = yy + 22 * np.sin(xx / 210) * (yy / h)
    m = cv2.remap(m, mapx, mapy, cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), .9)
    light = .35 + .65 * radial(h, w, w * .7, h * .2, w * 1.1, h * 1.1)
    a = np.clip(m * light * 255, 0, 255)
    rgba = np.dstack([np.full((h, w), c, np.float32) for c in col] + [a]).astype(np.uint8)
    cv2.imwrite(str(OUT / name), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))


# ---------- 7) Yakın plan çim (dergi için fotoğrafik şerit) ----------
def cim(name, w=1080, h=600, seed=61):
    r = np.random.default_rng(seed)
    img = np.zeros((h, w, 3), np.float32) + np.array([14, 58, 30])
    bl = np.zeros((h, w), np.float32)
    for _ in range(26000):
        x0, y0 = r.integers(0, w), r.integers(0, h + 40)
        ln = r.integers(18, 54); ang = r.normal(-1.57, .22)
        x1, y1 = int(x0 + ln * np.cos(ang)), int(y0 + ln * np.sin(ang))
        cv2.line(bl, (int(x0), int(y0)), (x1, y1), float(r.uniform(.4, 1)), 1, cv2.LINE_AA)
    bl = cv2.GaussianBlur(bl, (0, 0), .6)
    img += bl[..., None] * np.array([60, 150, 70]) * .55
    stripes = ((np.floor(np.arange(w) / 135) % 2) * .14 + .86)[None, :, None]
    img *= stripes
    img *= (.5 + .7 * radial(h, w, w * .55, -80, w, h * 1.4))[..., None]
    save(name, grain(img, 6, seed))


if __name__ == "__main__":
    stadyum("stadyum-gece.jpg", 3, 900)
    stadyum("stadyum-gece-2.jpg", 9, 1060)
    yayin("yayin-lacivert.jpg")
    kagit_beyaz("kagit-beyaz.jpg")
    arsiv_yesil("arsiv-yesil.jpg")
    kupur("kupur.png")
    file("file-beyaz.png")
    file("file-krem.png", col=(236, 224, 190))
    cim("cim.jpg")
    print("ok", sorted(p.name for p in OUT.iterdir()))


# ---------- 8) Kapalı salon (voleybol/basketbol): parlak zemin, perspektif çizgiler, file bandı, tavan ışıkları ----------
def salon(name, seed=71, floor=(28, 70, 150), court=(214, 110, 40), net=True):
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    top = 760
    base = np.array([4, 9, 26], np.float32) * np.ones((H, W, 1), np.float32)
    # tavan ışık sıraları (bokeh)
    L = np.zeros((H, W), np.float32)
    for row in range(4):
        yy = 90 + row * 120; n = 7 + row * 2
        for k in range(n):
            xx = int((k + .5) * W / n + r.normal(0, 8)); rad = 10 - row * 2
            cv2.circle(L, (xx, yy), max(3, rad), 1, -1, cv2.LINE_AA)
    L = cv2.GaussianBlur(L, (0, 0), 6) * 2.2 + cv2.GaussianBlur(L, (0, 0), 30) * 3
    base += L[..., None] * np.array([150, 175, 230])
    base += (radial(H, W, W / 2, 300, 900, 520) ** 2)[..., None] * np.array([30, 50, 110])
    # tribün silüeti
    st = (y > top - 260) & (y < top)
    base[st] = base[st] * .5 + np.array([10, 18, 44]) * .5
    bok = np.zeros((H, W), np.float32)
    for _ in range(700):
        cv2.circle(bok, (int(r.integers(0, W)), int(r.integers(top - 250, top))), int(r.integers(1, 4)), float(r.uniform(.3, 1)), -1, cv2.LINE_AA)
    base += cv2.GaussianBlur(bok, (0, 0), 2)[..., None] * np.array([150, 170, 230]) * .45
    # parlak zemin: dış alan mavi, saha turuncu (perspektif yamuk)
    fl = y >= top
    py_ = np.clip((y - top) / (H - top), 0, 1)
    halfw = 260 + py_ * 900
    inside = np.abs(x - W / 2) < halfw
    col = np.where(inside[..., None], np.array(court, np.float32), np.array(floor, np.float32))
    wood = (np.sin(x / (4 + py_ * 16) + noise(H, W, 60, 2, seed) * 3) * .5 + .5) * .08 + .92
    floorimg = col * wood[..., None] * (.45 + .75 * py_[..., None])
    # yansıma: tavan ışıklarının zeminde uzayan yansıması
    refl = cv2.GaussianBlur(np.flipud(L), (0, 0), sigmaX=6, sigmaY=40)
    refl = np.roll(refl, top * 2 - H, axis=0)
    floorimg += refl[..., None] * np.array([120, 130, 160]) * .5
    lines = np.zeros((H, W), np.float32)
    for side in (-1, 1):
        cv2.line(lines, (int(W / 2 + side * 260), top), (int(W / 2 + side * 1160), H), 1, 4, cv2.LINE_AA)
    cv2.line(lines, (int(W / 2 - 330), top + 70), (int(W / 2 + 330), top + 70), 1, 4, cv2.LINE_AA)
    cv2.line(lines, (int(W / 2 - 560), top + 300), (int(W / 2 + 560), top + 300), 1, 5, cv2.LINE_AA)
    floorimg += (lines * fl)[..., None] * np.array([235, 235, 230]) * .8
    base = np.where(fl[..., None], floorimg, base)
    if net:  # file bandı: saha ortasında, üst kenar beyaz bant
        ny = top + 40
        mesh = np.zeros((H, W), np.float32)
        for xx in range(0, W, 14): cv2.line(mesh, (xx, ny - 200), (xx, ny), 1, 1, cv2.LINE_AA)
        for yy in range(ny - 200, ny, 14): cv2.line(mesh, (0, yy), (W, yy), 1, 1, cv2.LINE_AA)
        base = base * (1 - mesh[..., None] * .35) + mesh[..., None] * np.array([30, 36, 50]) * .35
        base[ny - 214:ny - 196, :] = np.array([235, 235, 230])
        cv2.line(base, (0, ny), (W, ny), (60, 60, 70), 3, cv2.LINE_AA)
    vig = radial(H, W, W / 2, H * .45, W * 1.05, H * .85) ** .55
    base *= (.3 + .7 * vig)[..., None]
    save(name, grain(base, 7, seed))


if __name__ == "__main__" and True:
    salon("salon-voleybol.jpg")
    salon("salon-basketbol.jpg", 73, floor=(26, 46, 110), court=(190, 128, 72), net=False)
