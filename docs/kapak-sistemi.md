# Forkas Arena — Master Carousel Kapak Sistemi
(Buğra'nın brief'i: 13 Ara 2026 17:02. Kod: `pipeline/v4/kapak.py`. Örnekler: `posts/onizleme-kapak/`, köşe başına 2 içerik.)

Kapak = carousel'in 1. sayfası. Ölçü 1080 × 1350 px (4:5). Kapakta sabit kimlik ve değişken içerik birlikte bulunur.
- **Kapak tek başına:** `python3 pipeline/v4/kapak.py spec.json out/` (spec: `{"covers":[…]}`).
- **Carousel içinde:** `tasarim.py --spec` dosyasında 1. sayfaya `{"type":"master","kose":…}` yazılır.

## 0. Ortak SABİT çerçeve (üç köşede aynı)
| Katman | Koordinat (x, y, w×h) | Değer |
|---|---|---|
| Logo | 64, 58 · 60×60 | brand/logo-yuvarlak.svg. Renkleri sabit; yeşil zemin yuvarlak halka. |
| Marka + köşe adı (BÜLTEN / DEV EKRAN / PERDE ARKASI) | 140, 56 | "FORKAS ARENA" Inter Display 800 25px .15em. Altında köşe adı 19px .26em. |
| Etiket (organizasyon) — logo etiket metninden otomatik (tasarim.comps_for: UFC, Olimpiyat, UEFA Kupası, EuroLeague, FIFA, Wimbledon…) | sağa yaslı, y 56–120 | Inter 800 20px .14em BÜYÜK HARF, içinde organizasyon logosu (34px). Markayla arasında en az 80px boşluk; sığmazsa etiket küçülür. |
| Kaynak satırı | 64, 1230 | Inter 600 15px, %70 opak. |
| İmza bandı | 64–1016, 1262–1306 | Üstte 1px çizgi. Solda "@FORKASARENA · KÖŞE", sağda "KAYDIR →" (Bülten'de "NO. x ·" öneki olabilir). Inter 700 17px .18em. |
| Güvenli alan | 64px yan boşluk; 0–1350 arası | Profil ızgarası 4:5 olduğu için kırpılma yok. Asıl odak 140–1060 arasında. |
| Film greni | tam sayfa | SVG feTurbulence, overlay, opaklık .06–.07. |

**Fontlar:** manşet ve rakam Anton · etiket ve gövde Inter Display (700/800) · veri IBM Plex Mono · arşiv metni TeX Gyre Bonum.
**Kurallar:** metin blokları arasında en az 18px boşluk (`CHECK_JS` "çakışma" uyarısı); başlıklar tek satır (`CHECK_JS` "2 satır / taşıyor" uyarısı verir, düzeltilmeden yayınlanmaz). Yazıların arkasında bulanık hale yok. Gerçek kişi fotoğrafı yok.

---

## 1. ARENA BÜLTEN — ana renk #1E3A8A · premium broadcast

**SABİT**
| Katman | Koordinat | Değer |
|---|---|---|
| Zemin | tam sayfa | Sahne görseli + lacivert degrade (alt %34'ü #081438 / .95). |
| Tarih alanı | 64, 160 | Yeşil kutu içinde "BÜLTEN", yanında tarih. Inter 800 21px .22em. |
| Bilgi bandı | 0, 902 · 1080×118 | Degrade #0B1F4D → #1E3A8A, üstte 5px #22C66B çizgi. |
| Bugün şeridi | 0, 1060 · 1080×150 | #22C66B, sol üst köşesi eğik kesik. |

**DEĞİŞKEN (otomasyon alanları)**
| Alan | Tür | Konum / kural |
|---|---|---|
| `sahne` | futbol · voleybol · basketbol · genel | Arka plan detayı: gece stadyumu / salon + file / salon parke / yayın paneli. |
| `date` | metin | "13 ARALIK 2026 · PAZAR" |
| `title` | metin, tek satır | 64, 206 · Anton 86px. Günün manşeti, en çok ~24 karakter. |
| `hero` | "skor" ya da "saat" | Kahraman alanı y 364–740, ortalı, metalik Anton (skor 420px, saat 310px). |
| `score` / `time` | "0-4" / "02.00" | Skordaki tire yeşil. |
| `hero_label` | metin | Ortalı, y 318, yeşil 20px .3em (ör. "DÜN GECE · 15. HAFTA"). |
| `home`, `away` | takım | y 762. Arma 96px beyaz halkada, ad Anton 38px. Logo yoksa 3 harfli monogram rozeti çıkar (uydurma logo değil). |
| `band_label`, `chips[]` | "GOLLER", ["Ad 17'"] | Bilgi bandında mono yeşil çipler, en çok 4. |
| `ticker` | {time, label, text, crests[]} | Bugün şeridi: saat Anton 84px, etiket, tek satır metin, en çok 2 arma. |
| `tag`, `comps[]` | organizasyon | Sağ üst etiket. |
| `source`, `no` | metin | Kaynak satırı; imzadaki sayı. |

---

## 2. DEV EKRAN — ana renk #FFFFFF · istatistik dergisi

**SABİT**
| Katman | Koordinat | Değer |
|---|---|---|
| Kâğıt zemin | tam sayfa | Kaplamasız beyaz kâğıt dokusu (#F3F1EA). |
| Lacivert blok | 0, 0 · 1080×640 | Eğik kesimli #1E3A8A; yayın dokusu multiply .55; sağ üstte yarım ton noktalar. |
| Etiket | 64, 172 | "ÖZEL DOSYA" yeşil kutuda + "GÜNÜN RAKAMI". Inter 800 20px .24em. |
| Seri numarası | sağa yaslı, 1036 | "NO. 001 · 13.12.2026", IBM Plex Mono 17px. |
| Kayıt işaretleri | 20/1026, 760 | Baskı detayı. |

**DEĞİŞKEN**
| Alan | Tür | Konum / kural |
|---|---|---|
| `number` | ≤4 karakter | 34, 208 · Anton. 2 hane 700px ("1" yoksa 580px), 3 hane 520px, 4 hane 400px. Laciverde 14/22px ofset gölge. Rakam bloktan beyaz kâğıda taşar. |
| `doku` | cim · parke · metal | Rakamın içine giydirilen yüzey: çim = futbol, parke = basketbol/salon, metal = dövüş, rekor ve diğerleri. |
| `unit` | [satır1, satır2] | 2 haneli rakamda 640, 236; uzun rakamda 64, 600. Anton 92px; 2. satır yeşil. |
| `range` | mono, `<br>` olabilir | 640, 440 |
| `line` | 1 cümle | 64, 820 · 620px genişlik, Inter 700 42px. |
| `meta`, `crests[]` | künye | 730, 826 · yeşil sol çizgi. |
| `grafik` | zaman_cizelgesi · saat · yuzde | y 1036–1230. Dakika çizelgesi (işaretler + vurgu aralığı) · halka saat + ilerleme çubuğu (deger/toplam) · yüzde çubuğu. |
| `tag`, `comps[]`, `no`, `date`, `source` | | |

---

## 3. PERDE ARKASI — ana renk #2ECC71 · belgesel / miras

**SABİT**
| Katman | Koordinat | Değer |
|---|---|---|
| Arşiv zemini | tam sayfa | Eskimiş yeşil kâğıt (#0B4A2B ailesi), vinyet. |
| Renk bloğu | 0, 250 · 760×620 | #2ECC71 %78, üzerinde arşiv dokusu multiply; sağ kenarı eğik. |
| Etiket | 64, 176 | Çerçeve içinde "ARŞİV" + "BİLİYOR MUYDUN?". Krem #F4EBD6, Inter 800 21px .26em. |
| Hikâye alanı | 64, 860 · 620px | TeX Gyre Bonum 44px, krem. |
| Tarih bandı | 0, 1130 · 1080×92 | Krem zemin, koyu yeşil Anton 50px; sağda ikincil bilgi. |
| Damga | 724, 820 · 270×270 | Çift halkalı, -12°. 3 satır: küçük / Anton 62px / küçük. |

**DEĞİŞKEN**
| Alan | Tür | Konum / kural |
|---|---|---|
| `year` | yıl ya da kilit sayı | 40, 290 · Anton 400px (5+ karakterde 280px). Krem, kâğıttan kesik etkisi, koyu ofset gölge. |
| `event` | olay başlığı, tek satır | 64, 700 · Anton 74px, krem etiket kutusunda. |
| `line` | 1 cümle | Hikâye alanı. |
| `stamp` | [üst, orta, alt] | ör. ["FİNAL","17.05","KOPENHAG"] |
| `date`, `date_right` | "17 MAYIS 2000 · KOPENHAG", "UEFA KUPASI FİNALİ" | Tarih bandı. |
| `motif` | kupur · kupa · halter | Olaya özgü motif, sağ üstte, yılın arkasında: bantlı gazete kupürü · kupür + kale filesi · ağırlık diskleri. Yeni motif eklenebilir (olimpiyat meşalesi, pist vb.); fotoğraf değil, grafik ya da doku olur. |
| `tag`, `comps[]`, `source` | | |

---

## 4. Otomasyon notları
- Arena Bülten, Dev Ekran ve Perde Arkası görevleri carousel'in 1. sayfasına `{"type":"master", "kose":…}` koyar. İç sayfalar v4 türleriyle devam eder (docs/v4-sanat-yonetimi.md).
- Sahne, doku ve motif içeriğin sporuna göre seçilir. Varsayılanlar: futbol → stadyum/çim; basketbol → salon parke; voleybol → salon file; dövüş, F1 ve diğerleri → genel/metal.
- Bilgiler iki kaynakla doğrulanır. Logosu olmayan takım için monogram rozeti kullanılır ve rapora "logo eksik" notu düşülür.
