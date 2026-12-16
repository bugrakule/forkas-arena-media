# Forkas Arena — Tasarım Sistemi 2.0 (Buğra, 15 Ara 2026)

v4 görsel dilinin üzerine kurulur: derin lacivert yüzeyler, gerçekçi ışık, katmanlı kompozisyon, güçlü tipografi. Bu belge otomasyonun uyduğu **sabit kuralları** tanımlar. Kod: `pipeline/v4/tasarim.py` (post), `kapak.py` (master kapak), `hikaye.py` (story).

## 1. Ortak marka DNA'sı (üç köşe)

| Öğe | Kural |
|---|---|
| Logo | `brand/logo-yuvarlak.svg`, sol üst; yanında 2 satır imza: **FORKAS ARENA** (25px, 800, harf arası .15em) + köşe adı (19px, .26em). `tasarim.hd()` — her köşede aynı boyut ve konum. |
| Sağ üst | Organizasyon etiketi (`tag` + `comps[]` logosu), 20px, 800, büyük harf. Tarih/etiket kutusu aynı yükseklikte. |
| Kenar boşluğu | Post: 64px dört yanda. Story: güvenli alan (aşağıda). |
| Başlık hiyerarşisi | Kicker (yeşil çizgi + 24px, .24em, büyük harf) → Başlık (Anton, büyük harf, TEK SATIR) → ana öğe (skor / rakam / yıl) → açıklama (Inter Display 700) → künye/kaynak. |
| Yazı tipleri | Anton (başlık, skor, rakam) · Inter Display (metin) · IBM Plex Mono (dakika, tarih, künye) · TeX Gyre Bonum (yalnız Perde Arkası anlatı metni). |
| Renkler | NAVY `#173B82`, NAVY2 `#0B1F4D`, INK `#0A1430`, GREEN `#22C66B` (vurgu), CREAM `#F4EBD6` (arşiv kâğıdı), WHITE. Kırmızı `#E5484D` yalnız düşme hattı / son dakika. |
| Alt imza | `@FORKASARENA · KÖŞE ADI` + `KAYDIR →`; üstünde ince çizgi ve kaynak satırı (17px). Her post sayfasında aynı yerde. |
| Grain | Her görselde aynı film grenı (`GRAIN`), opaklık .06–.07. |

## 2. Köşelerin farklı karakteri

| | ARENA BÜLTEN (sol sütun) | DEV EKRAN (orta sütun) | PERDE ARKASI (sağ sütun) |
|---|---|---|---|
| Baskın zemin | Lacivert gece / yayın dokusu | Beyaz kâğıt; lacivert blok üstte (HEDEF: ızgarada beyaz baskın görünmeli, bkz. §6 notu) | Arşiv yeşili + krem kâğıt |
| Anlatım | Skor ve sonuç; dinamik yayın grafiği, ışık | Tek dev rakam + anlamı; grafik (zaman şeridi, çubuk) | Tarih, kupür, damga, belgesel atmosfer |
| Ana öğe | Skor / olay kartları | Rakam (Anton, dokulu) | Yıl veya kilit rakam (krem) |
| Vurgu | Yeşil şerit (ticker) | Yeşil birim yazısı | Krem damga |

## 3. Bilgi hiyerarşisi (her paylaşımda önce içerik türü belirlenir)

- **Maç sonucu:** başlık → takımlar → dev skor → gol akışı (kronolojik) → lig/puan notu → kaynak.
- **Puan durumu:** lig → hafta → sıra → takım + puan → (anlamlıysa) bölge işaretleri ve açıklaması.
- **İstatistik:** rakam → rakamın anlamı (birim) → açıklama cümlesi → organizasyon/tarih → kaynak.
- **Tarihsel hikâye:** olayın adı → yıl/tarih → ana hikâye → destekleyici bilgiler.
Bilgiler aynı ağırlıkta sunulmaz; görsele 1 saniye bakan en önemli bilgiyi görmelidir.

## 4. Instagram Story güvenli alanı (ZORUNLU)

Tuval 1080×1920. Önemli her öğe (logo, köşe başlığı, lig etiketi, skor, metin, kaynak, @hesap):
- üstten **≥ 220px** (ilerleme çizgileri + profil satırı), alttan **≥ 270px** (mesaj alanı), yanlardan **≥ 60px** içeride (Buğra, 16 Ara: yatayda tam genişlik, yazılar okunur büyüklükte).
- Arka plan, doku, soluk armalar, çapraz bölünme tam ekran devam eder.

Uygulama (`hikaye.py`): şablonlar 96–1836 bandına çizilir; `FRONT` işaretinden sonraki ön katman `.safe` ile 220–1650 bandına ölçeklenir (k = 1430/1740 ≈ 0,822). Yatayda sanal genişlik WV = (1080 − 2·(60 − 64k))/k: `left/right:64px` ile çizilen paneller ölçek sonrası tam 60px kenara oturur. Ön katmanda sabit `left:NNNpx` yerine `right:` ya da esnek düzen kullan. Arka plan katmanları `FRONT` öncesindedir. Yeni story türü yazarken: arka plan → `{FRONT}` → `head()`, içerik, `foot()`.

## 5. Story şablonları — sabit ve değişken alanlar

Koordinatlar şablon (ölçek öncesi) koordinatıdır; ekrandaki konum = 220 + (y − 96)·0,822.

| Tür | Sabit | Değişken (spec) |
|---|---|---|
| `macOnu` (maç önü / tekil skor) | Çapraz bölünme (118°, yeşil 1%), soluk dev armalar (720px), takım satırları (arma 200px + Anton 84px) | `home, away, time` (saat veya skor "1–3"), `kicker, title, tag, comps`, maç önü: `info[[k,v]]×4`, sonuç: `events[[dk,"h"/"a",oyuncu]]`, `note`, `source` |
| ↳ Maç akışı (`events` varsa) | Panel y=1300; 0–90+ eksen, 15'lik çentikler, gol noktaları (ev beyaz, deplasman yeşil), yoğunluk şeridi "N DK · M GOL"; altında dikey bağlantı çizgisi + satırlar | Aynı takımın art arda golleri tek satırda birleşir; aynı oyuncunun dakikaları virgülle. Kronoloji korunur. |
| `sonuc` | Gece stadı, metalik dev skor (520px), armalar 190px, gol bandı y=1380 | `home, away, score, goals[], text` |
| `flas` | Yayın paneli, dev rakam 640px, künye ızgarası y=1330 | `flash, number, unit, line, info[], extra` |
| `liste` | Eğik şeritler, satır başına iki arma + skor | `matches[{h,a,s,hg,ag}]` |
| `puan` | Satır 74px, sıra (Anton) + arma + takım + puan kutusu; **tek takım vurgusu yok** | `table[{t,p,(o,g,b,m,av)}]` (G/B/M/AV yalnız doğrulanırsa gösterilir), `zone{ust[],alt[]}` + `zone_legend{ust,alt}` (bölge yalnız anlamı yazılıysa) |
| `arsiv` | Arşiv yeşili, kupür, damga, kesik yıl | `year, line, stamp[3], crest, date` |

## 6. Profil ızgarası

- Izgara 3 sütundur ve en yeni gönderi **sol üstte** durur. Sol = lacivert (Bülten), orta = beyaz (Dev Ekran), sağ = yeşil (Perde Arkası) düzeni için bir günün 3 postu **Perde Arkası 10:00 → Dev Ekran 14:00 → Bülten 19:00** sırasıyla yayınlanır (en son atılan sol üste gelir; Buğra, 15 Ara).
- Günde tam 3 post; fazladan/yeniden atılan her post sütunları kaydırır (silinen post da öyle). Yeniden paylaşımda üçlü bütün olarak yeniden atılır.
- Instagram ızgarası postu 3:4 kırpar: önemli öğeler 1080×1350 tuvalin dikey ortadaki 1080×1440'ı değil, üst/alt 45px dışında kalan bölgede durur (mevcut 64px kenar bunu karşılar).
- Son kontrol: tekil görsel + son 6 postun 3 sütunlu ızgara önizlemesi (`docs/izgara` için örnek betik: posts/*/01-*.jpg → 3:4 kırp → 3×N).

## 7. Fotoğraf ve posta özel tasarım (Buğra, 15 Ara)
- Fotoğraf varsayılandır: `foto`, `foto_kaynak`, `foto_alt` (spec). İşleme köşeye göre: Bülten lacivert ikili ton; Dev Ekran yalnız lacivert blokta çarpma; Perde Arkası eğik arşiv baskısı (kupürün yerine) + soluk sepya-yeşil zemin. Hikâyelerde `foto()` lacivert ikili ton.
- Sabit DNA: logo + köşe imzası, 64px kenar, tipografi ailesi, renk kodları, kaynak + alt imza satırı. Değişken: kompozisyon, motif, fotoğraf, grafik, vurgu öğesi. Uzaktan bakınca köşenin rengi okunur; her post kendi konusunun görsel fikrini taşır.
