# Forkas Arena — v4 Sanat Yönetimi Şartnamesi
(Buğra'nın "ART DIRECTION RESET" brief'i, 13 Ara 2026 16:45. Onaylanana kadar ÖNERİ durumundadır; yayında hâlâ onaylı şablonlar kullanılır.)

Üretim: `python3 pipeline/v4/dokular.py` (yüzeyler, bir kez) → `python3 pipeline/v4/tasarim.py <klasör>` (altı sayfa, 1080×1350).
Örnekler: `posts/onizleme-v4/`.

## 1. Aile kuralları (üç köşede ortak)
- **Standart başlık:** sol üstte Forkas logosu (renkleri sabit) + FORKAS ARENA, altında köşe adı. Sağ üstte, aynı satırda organizasyon etiketi, içinde organizasyon logosu. Marka ile etiket arasında en az 80 px boşluk bırakılır; sığmazsa etiket küçülür.
- **Alt bant:** solda "Kaynak: …", sağda sayfa noktaları ve "KAYDIR →". Tek sayfalık işlerde yalnızca kaynak yazılır.
- **Tipografi:**
  - Manşet ve rakam: Anton.
  - Mikro etiket: Inter Display 800, harf aralığı .2–.26em, BÜYÜK HARF.
  - Veri ve dakika: IBM Plex Mono.
  - Arşiv metni: TeX Gyre Bonum (serif).
- **Tek satır kuralı:** başlıklar asla iki satıra düşmez. Bu, `CHECK_JS` tarafından denetlenir.
- **Renkler:** lacivert #173B82 / #0B1F4D, yeşil #22C66B, krem #F4EBD6, mürekkep #0A1430.
- **Doku:** her sayfada ince film greni (SVG feTurbulence). Yazının arkasında bulanık hale yoktur, yazılar keskindir.
- **Görsel:** gerçek kişi fotoğrafı ya da yapay zekâ ile üretilmiş sporcu görseli kullanılmaz. Yüzeyler prosedürel ve fotoğrafik görünümlüdür:
  - gece stadyumu
  - fırçalanmış yayın paneli
  - kaplamasız dergi kâğıdı
  - arşiv yeşili kâğıt
  - gazete kupürü
  - kale filesi
  - yakın plan çim

## 2. ARENA BÜLTEN — Lacivert · "Premium sports broadcast"
- **Kapak · Gece manşeti:**
  - Zemin: gece stadyumu (sağ üstte projektör, hacimsel ışık, bulanık tribün ve bokeh, perspektifli çim). Alt yarı koyu degradeyle kapanır.
  - Manşet skor: metalik degradeli dev Anton "0–4"; tire yeşil.
  - Takımlar skorun altında, arma ve isimle.
  - Yayın alt bandı: GOLLER, dakika çipleri yeşil kutu içinde.
  - Yeşil eğik şerit: "19.00 · Bu akşam…", maç armaları üst üste.
- **Dün gece · Skor tabelası:**
  - Her maç eğik kesimli bir yayın şeridi; sol kenarı yeşil, skor kutusu koyu.
  - Manşet maç beyaz şeritte ve daha büyük. Goller mono yazıyla, ilgili takımın tarafında.
  - Arkada dev, soluk hafta numarası ("15").
- **Bugün · Maç önü grafiği:**
  - Çapraz bölünme: sol lacivert, sağ rakip rengi, ortada yeşil kesik çizgi.
  - Dev armalar kenarlardan taşar, soluk durur. Ön planda arma, takım adı ve "19.00".
  - Bilgi paneli: SAAT / KANAL / STAT / HAKEM. Altında beyaz eğik şeritte diğer maç.

## 3. DEV EKRAN — Beyaz · "Luxury editorial sports magazine"
- Kâğıt zeminin üst kısmında eğik kesimli lacivert renk bloğu var: yayın dokusuyla çarpılmış, köşesinde yarım ton noktalar.
- **Rakam:** dev Anton "17". İçi fotoğrafik çim dokusuyla doldurulur (background-clip:text) ve laciverde ofset gölge alır. Rakam renk bloğundan beyaz kâğıda taşar.
- **Sağ sütun:** birim ("DAKİKADA / 3 GOL", ikinci satır yeşil), altında mono yazıyla aralık.
- **Alt kısım:** dergi gövde cümlesi, yanında yeşil çizgili künye ve armalar.
- **Bilgi grafiği:** 0–90 dakika çizelgesi. Goller işaretli, 17–34 arası yeşille vurgulanır ("17 DK").
- **Baskı detayları:** ÖZEL DOSYA etiketi, sayı ve tarih (NO. 001), kayıt işaretleri.

## 4. PERDE ARKASI — Yeşil · "Premium sports documentary / archival"
- **Kapak · Arşivden çıkan hikâye:**
  - Zemin: eskimiş arşiv yeşili; çok soluk kale filesi ve vinyet.
  - Sağ üstte bantlanmış, sararmış gazete kupürü. Kupürün metni okunmaz, yalnızca baskı dokusudur.
  - "2000" kâğıttan kesilmiş gibi: krem, koyu yeşil ofset gölgeli. Kupürün üstüne biner.
  - Serif hikâye cümlesi; "FİNAL 17.05 KOPENHAG" damgası.
  - Alt kısımda krem tarih bandı: "17 MAYIS 2000 · KOPENHAG".
- **İç sayfa · Maç dosyası:**
  - Krem maç künyesi şeridi: GS 0-0 Arsenal, "PEN. 4-1".
  - Dört arşiv kartı asimetrik ve hafif döndürülmüş; raptiyeli, üst kenarı yeşil.
  - Her kartta "DOSYA 0X" etiketi, dev Anton veri ve serif açıklama.

## 5. Kaçınılanlar (brief §4)
Düz zemin üzerine tek sayı; çizgi kompozisyonu; boş kalmış tuval; yalnızca yazı boyutuyla kurulan hiyerarşi; dashboard ve PowerPoint görünümü; her sayfada aynı kompozisyon.

## 6. Açık konular
- Organizasyon logosu olmayan etiketler (voleybol, UEFA Kupası 2000) logosuz kalır.
- Kupa ya da arşiv fotoğrafı yalnızca serbest lisanslı kaynaktan ve atıfla kullanılabilir. Bu ortam dosya indiremediği için şimdilik prosedürel yüzeyler kullanılıyor.
