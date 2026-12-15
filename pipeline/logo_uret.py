"""Forkas Arena logo seti v2 (Buğra, 15 Ara: A rafine sembol + B yatay kilit).
Sembol korunur (top + çatal dikiş + başlangıç noktası); renkler DS 2.0, dikiş inceltildi, topun içinde kırpılır.
Kilit: FORKAS ve ARENA aynı genişlikte (sol-sağ hizalı), Anton yazı yollara çevrilir (font gerekmez).
Açık zemin: lacivert FORKAS + yeşil ARENA. Koyu zemin: beyaz yazı.
Çalıştır: python3 pipeline/logo_uret.py"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

R = Path(__file__).resolve().parent.parent
B = R / "brand"
NAVY, GREEN, WHITE = "#173B82", "#22C66B", "#FFFFFF"
FONT = TTFont(Path.home() / ".local/share/fonts/Anton-Regular.ttf")
GS, CMAP, HMTX = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["hmtx"]
CAP = FONT["OS/2"].sCapHeight

def ic(gid, bg=True):
    """Sembolün iç çizimi (1080×1080 koordinat). bg: yeşil disk."""
    d = f'<circle cx="540" cy="540" r="540" fill="{GREEN}"/>' if bg else ""
    return (d + f'<g transform="translate(540 540) scale(1.4) translate(-540 -540)">'
        f'<defs><clipPath id="{gid}"><circle cx="540" cy="540" r="330"/></clipPath></defs>'
        f'<circle cx="540" cy="540" r="330" fill="{NAVY}"/>'
        f'<g clip-path="url(#{gid})"><g transform="rotate(-20 540 540)" stroke="{WHITE}" stroke-width="34" stroke-linecap="round" fill="none">'
        '<path d="M300 540 Q420 548 530 540"/><path d="M530 540 Q640 528 840 300"/><path d="M530 540 Q640 552 840 780"/></g></g>'
        f'<g transform="rotate(-20 540 540)"><circle cx="300" cy="540" r="52" fill="{GREEN}" stroke="{WHITE}" stroke-width="12"/></g></g>')

def dogal(txt, h, iz=0.0):
    """Kelimenin doğal mürekkep genişliği (+ harf arası iz·h)."""
    from fontTools.pens.boundsPen import BoundsPen
    s = h / CAP; gl = [GS[CMAP[ord(c)]] for c in txt]
    b0 = BoundsPen(GS); gl[0].draw(b0); b1 = BoundsPen(GS); gl[-1].draw(b1)
    return (sum(HMTX[CMAP[ord(c)]][0] for c in txt[:-1]) + b1.bounds[2] - b0.bounds[0]) * s + iz * h * (len(txt) - 1)

def kelime(txt, x, y_base, h, width):
    """Kelimeyi yol olarak çiz: büyük harf yüksekliği h, toplam genişlik width (harf arası ayarlanır)."""
    s = h / CAP
    adv = [HMTX[CMAP[ord(c)]][0] * s for c in txt]
    # son harfin sağ boşluğunu at: gerçek mürekkep genişliğiyle hizala
    gl = [GS[CMAP[ord(c)]] for c in txt]
    from fontTools.pens.boundsPen import BoundsPen
    bnd = []
    for g in gl:
        bp = BoundsPen(GS); g.draw(bp); bnd.append(bp.bounds)
    ink = sum(adv[:-1]) + bnd[-1][2] * s - bnd[0][0] * s
    gap = (width - ink) / (len(txt) - 1)
    out, cx = [], x - bnd[0][0] * s
    for g, a in zip(gl, adv):
        p = SVGPathPen(GS); g.draw(TransformPen(p, (s, 0, 0, -s, cx, y_base))); out.append(p.getCommands())
        cx += a + gap
    return " ".join(out)

def kilit(ust, alt, ad):
    S = 400                     # sembol çapı
    H = 168                     # büyük harf yüksekliği
    ara = 36                    # iki satır arası
    tx = S + 56                 # yazı başlangıcı
    top = (S - (2 * H + ara)) / 2
    Wd = dogal("FORKAS", H, 0.03)  # ortak genişlik: FORKAS doğal + hafif iz; ARENA buna yayılır
    f = kelime("FORKAS", tx, top + H, H, Wd)
    a = kelime("ARENA", tx, top + 2 * H + ara, H, Wd)
    w = tx + Wd
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{S}" viewBox="0 0 {w:.0f} {S}" role="img" aria-label="Forkas Arena logosu">'
        f'<g transform="scale({S/1080})">{ic("k"+ad)}</g>'
        f'<path d="{f}" fill="{ust}"/><path d="{a}" fill="{alt}"/></svg>\n')
    (B / f"logo-kilit-{ad}.svg").write_text(svg)

ARIA = 'role="img" aria-label="Yeşil zeminde Forkas lacivert top; beyaz çatal dikiş ve yeşil başlangıç noktası (v2)"'
(B / "logo-yuvarlak.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" {ARIA}>{ic("y")}</svg>\n')
(B / "logo.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" {ARIA}>'
    f'<rect width="1080" height="1080" fill="{GREEN}"/>{ic("k", bg=False)}</svg>\n')
kilit(NAVY, GREEN, "acik")
kilit(WHITE, WHITE, "koyu")
print("ok")
