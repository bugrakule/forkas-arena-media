# Forkas Arena — Görsel Kimlik v2 · Teknik Şartname

Uygulama: `pipeline/kose_v2.py` · Örnek veri: `posts/onizleme-v2/*.json` · Fontlar: `brand/fonts/` (OFL)
Tüm koordinatlar 1080 × 1350 px tuval üzerinde, sol-üst köşe (0,0). X = sol kenar, Y = üst kenar.

## 0. Ortak sistem (üç köşe)

**Tuval ve ızgara**
- Tuval 1080 × 1350 (4:5). Kenar boşluğu sol/sağ 68 px → içerik alanı X 68–1012 (944 px).
- 12 kolon: 64 px kolon + 16 px oluk. Taban ızgara 8 px.
- Güvenli alan (profil 3:4 kırpması): X 34–1046. Önemli içerik X 68–1012 içinde kalır.

**Tipografi (3 aile)**
| Rol | Aile | Ağırlık | Kullanım |
|---|---|---|---|
| Başlık / skor / rakam | Barlow Condensed | 600 / 700 / 800 (Dev Ekran rakamı 200) | Tümü büyük harf |
| Okuma metni | Manrope | 600 / 700 | Cümleler, goller |
| Mikro tipografi | IBM Plex Mono | 500 | Büyük harf, harf aralığı .14em |
Türkçe büyük harf: İ, Ş, Ğ, Ç, Ö, Ü dâhil; `lang=tr` ile dönüştürülür.

**Renkler**
| Ad | Kod | Rol |
|---|---|---|
| Lacivert | #1E3A8A | Bülten zemini; Ekran ve Perde yazısı |
| Yeşil | #2ECC71 | Perde zemini; Bülten ve Ekran vurgusu |
| Krem | #EFE6D2 | Bülten yazısı; Ekran bilgi bandı; Perde ofset baskı |
| Beyaz | #FFFFFF | Ekran zemini |
| Mürekkep (yardımcı) | #0E1B3D | Ekran okuma metni |
İkincil yazı: ana yazı rengi %60–72 opaklık. İnce çizgi: ana yazı rengi %22–35 opaklık.

**Sabit çerçeve (her sayfa, katman en üstte, grenden hemen önce)**
| Öğe | Konum | Stil |
|---|---|---|
| Logo işareti | X 68, Y 62, 34×34 | Daire |
| "FORKAS ARENA" | X 116, Y 69 | Plex Mono 500, 18 px |
| "<KÖŞE> · NO. 001" | Sağ kenar 1012, Y 69 | Plex Mono 500, 18 px, sağa yaslı |
| Üst çizgi | Y 116, X 68–1012 | 1 px, ana yazı rengi |
| Alt çizgi | Y 1262, X 68–1012 | 1 px, ana yazı rengi |
| Kaynak | X 68, Y 1282 | Plex Mono 500, 18 px, "KAYNAK: …", ikincil renk |
| Sayfa no | Sağ 1012, Y 1282 | Plex Mono 18 px, "01 / 03  →" (son sayfada ok yok) |

**Logo yer tutucusu:** daire; Bülten'de krem dolgu (#EFE6D2), Ekran/Perde'de dolgusuz. Logo, dairenin %72'si kadar, `contain`. Çerçeve, gölge yok.

**Doku:** tüm sayfa üstünde fractal-noise gren (baseFrequency .85, 3 oktav). Opaklık: Bülten .05 (beyaz gren), Ekran .035 (siyah gren), Perde .06 (siyah gren).

**Katman sırası (alttan üste):** 1 zemin rengi → 2 bant/şerit blokları → 3 büyük rakam/skor → 4 metinler ve logolar → 5 çizgiler → 6 sabit çerçeve → 7 gren.

**Yasaklar:** kart/kutu içine alma, yuvarlak köşeli paneller, gradient, neon, parlama, gölge (Perde ofset baskı hariç), illüstrasyon, saha/top çizimi, fotoğraf.

## 1. ARENA BÜLTEN — lacivert, 3 sayfa (10:00)

Zemin #1E3A8A · ana yazı krem · vurgu yeşil.

**Sayfa 1 — Kapak**
| Öğe | Konum / ölçü | Stil |
|---|---|---|
| "ARENA / BÜLTEN" | X 68, Y 150 | Barlow Condensed 800, 132 px, satır .86, iki satır |
| Tarih + gün | Sağ 1012, Y 196 | Plex Mono 20 px, satır 1.6; gün yeşil |
| Yeşil kalın çizgi | X 68–1012, Y 392, 8 px | #2ECC71 |
| İnce çizgi | Y 408 | 1 px krem |
| Ev sahibi | X 68, Y 468: logo 96 + ad | Barlow 700, 56 px, aralık 20 |
| Deplasman | Sağ 1012, Y 468: ad + logo 96 (ters sıra) | Barlow 700, 56 px |
| Skor | Ortalı, Y 560 | Barlow 800, 430 px, satır .82; tire yeşil, ağırlık 300 |
| Goller | Ortalı, Y 948 | Manrope 600, 30 px; ayraç " · " |
| Çizgi | Y 1068 | 1 px krem |
| "BUGÜN" | X 68, Y 1110 | Plex Mono 20 px, yeşil |
| Bugünün maçı | X 248, Y 1088 | Barlow 600, 60 px |
| İnce çizgi | Y 1190 | krem %28 |

**Sayfa 2 — Dün Gece**
| Öğe | Konum / ölçü | Stil |
|---|---|---|
| Başlık | X 68, Y 142 | Barlow 800, 168 px |
| Künye "ARENA BÜLTEN / tarih" | Sağ 1012, Y 254 | Plex Mono 18 px, ikincil |
| Yeşil çizgi | Y 318, 8 px | |
| Lig başlığı | X 68, ilk Y 400 | Plex Mono 20 px yeşil + altında 1 px krem çizgi (Y+38) |
| Satır (132 px yükseklik) | ev: X 68–446 sağa yaslı (ad + logo 72); skor: X 446–634 ortalı; dep: X 634–1012 (logo 72 + ad) | Ad Barlow 600 50 px; skor Barlow 800 88 px, tire yeşil 300 |
| Satır ayırıcı | her satır altı | krem %28, 1 px |
| Lig blokları arası | 46 px | |
Kapasite: 2 lig başlığı + 4 satır (sayfa başına en çok 5 satır; fazlası yeni sayfa).

**Sayfa 3 — Bugün**
| Öğe | Konum / ölçü | Stil |
|---|---|---|
| Başlık + künye + yeşil çizgi | Sayfa 2 ile aynı | |
| Normal maç (yükseklik 200) | çizgi Y 400; saat X 68 Y 424; takımlar X 300 Y 424 (logo 60 + ad); kanal X 300 Y 500 | Saat Barlow 800 104 px; ad Barlow 600 44 px; kanal Plex Mono 19 px ikincil |
| Öne çıkan maç | yeşil çizgi 6 px Y 600; saat X 68 Y 640; kanal sağ 1012 Y 646; ev X 68 Y 862 (logo 120 + ad); dep X 68 Y 1002 | Saat Barlow 800 236 px YEŞİL; ad Barlow 700 92 px |
Kural: günün en önemli maçı her zaman en alttaki büyük blok; diğer maçlar üstte normal satırlarda (en çok 2).

## 2. DEV EKRAN — beyaz, tek görsel (13:00)

Zemin #FFFFFF · yazı lacivert · krem bant · yeşil sınırlı.

| Öğe | Konum / ölçü | Stil |
|---|---|---|
| Krem bilgi bandı | X 0–1080, Y 880, yükseklik 300 | #EFE6D2 |
| "DEV EKRAN" | X 68, Y 146 | Barlow 800, 64 px |
| "GÜNÜN RAKAMI · NO. 001" | X 68, Y 218 | Plex Mono 18 px ikincil |
| Kahraman rakam | X 52, Y 196 | Barlow Condensed 200 (ExtraLight), 820 px, satır .82, harf aralığı −.035em; en çok 3 karakter |
| Vurgu çubuğu | X 700, Y 676, 8 × 120 | Yeşil |
| Birim (2 satır) | X 728, Y 666 | Barlow 700, 72 px, satır .92 |
| Açıklama cümlesi | X 68, Y 920, genişlik 640 | Manrope 600, 38 px, satır 1.32, #0E1B3D |
| Künye | Sağ 1012, Y 928 | Plex Mono 17 px |
| Zaman/ölçek çizelgesi | X 68–1012, Y 1132, 2 px | 0'–90' ölçeği; 5' çentik 10 px, 15' çentik 18 px; etiket 0'/45'/90' Plex Mono 17 px |
| Veri aralığı | çizelge üstünde Y 1118, 28 px yükseklik | Yeşil blok; uç etiketleri Y 1084, Plex Mono 17 px |
Not: çizelge istatistiğin türüne göre değişir (dakika aralığı, yüzde çubuğu, sezon ölçeği). Rakam 4 karaktere çıkarsa punto 640 px'e iner.

## 3. PERDE ARKASI — yeşil, 2 sayfa (19:00)

Zemin #2ECC71 · yazı lacivert · krem ofset baskı.

**Sayfa 1 — Kapak**
| Öğe | Konum / ölçü | Stil |
|---|---|---|
| "PERDE / ARKASI" | X 68, Y 146 | Barlow 800, 112 px, satır .86 |
| "BİLİYOR MUYDUN? / ARŞİV · 001" | Sağ 1012, Y 158 | Plex Mono 20 px, satır 1.7 |
| Çift çizgi | Y 362 ve 368 | 1 px lacivert |
| Yıl — ofset katman | Ortalı, Y 404, +9/+9 px kaydırma | Barlow 800, 420 px, KREM |
| Yıl — ana katman | Ortalı, Y 404 | Barlow 800, 420 px, lacivert |
| Hikâye cümlesi | X 150–930, Y 790, ortalı | Manrope 700, 44 px, satır 1.3 |
| Kısa çizgi | X 340–740, Y 980 | 1 px |
| Tarih · şehir | Ortalı, Y 1006 | Plex Mono 22 px, harf aralığı .26em |
| Baskı kayıt işaretleri | (82, 1200) ve (998, 1200) | 28 px artı + 16 px halka, 1.5 px |

**Sayfa 2 — Hikâye**
| Öğe | Konum / ölçü | Stil |
|---|---|---|
| Başlık (2 satır) | X 68, Y 146 | Barlow 800, 128 px |
| Künye | Sağ 1012, Y 176 | Plex Mono 18 px |
| Çift çizgi | Y 388 ve 394 | |
| Madde 01–02 (sayısal, iki kolon) | X 68 ve 572; indeks Y 420; değer Y 446; cümle Y 640 (genişlik 420/440) | İndeks Plex Mono 16; değer Barlow 800 220 px; cümle Manrope 600 32 px |
| Dikey ayırıcı | X 532, Y 420, 330 px | 1 px |
| Madde 03–04 (satır) | çizgi Y 800 / 990; indeks X 68; etiket X 128 Y+22; cümle X 470 Y+30 (genişlik 542) | Etiket Barlow 800 76 px |
Kural: ilk iki madde sayısal (skor, yıl, rakam), son iki madde sözel. Sayısal madde yoksa dört madde satır düzeninde.

## 4. Carousel tutarlılığı
- Sabit çerçeve, kenar boşlukları ve çizgi Y değerleri tüm sayfalarda aynı.
- İç sayfa başlığı her zaman X 68, Y 142, Barlow 800; künye sağda aynı yükseklikte.
- Bülten iç sayfalarında başlık altı yeşil 8 px çizgi Y 318; Perde iç sayfasında çift çizgi.
- Sayfa numarası "01 / 03" biçimi; son sayfada ok yok.
- Metin taşarsa punto küçültülmez; satır/öğe sonraki sayfaya alınır.
