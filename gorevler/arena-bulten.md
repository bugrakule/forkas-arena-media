# ARENA BÜLTEN — mavi sütun (her gün 19:00, kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Arena Bülten] gorevler/_ortak.md ve gorevler/arena-bulten.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 19:00. Izgara sırası (Buğra, 15 Ara): günlük yayın Perde Arkası 10:00 → Dev Ekran 14:00 → Bülten 19:00; en son atılan sol üste geldiği için profilde soldan sağa lacivert → beyaz → yeşil okunur. Bülten 19:00: Günün Özeti = önceki Bültenden bu yana biten maçlar (dün akşam + bugün); Yakında = bu akşamdan itibaren.

Dünün Özeti + Günün Menüsü tek gönderide (Buğra, 12 Ara). TASARIM v4 (Buğra onayı 13 Ara 16:55 — "premium sports broadcast", lacivert): `python3 pipeline/v4/tasarim.py --spec spec.json out/`. Şartname: docs/v4-sanat-yonetimi.md; örnek: posts/onizleme-v4/.
- MASTER KAPAK (Buğra, 13 Ara 17:02): carousel'in 1. sayfası `{"type":"master","kose":"bulten", …}` — alanlar docs/kapak-sistemi.md §1. Sahne/doku/motif içeriğin sporuna göre seçilir.
- Tara: DÜNÜN önemli sonuçları (önce Türk takımları tüm branşlarda, Süper Lig, Avrupa kupaları, milli takımlar; sonra Avrupa'nın büyük maçları, NBA/EuroLeague, voleybol, tenis, F1, DÖVÜŞ SPORLARI (UFC/MMA, boks), satranç) ve BUGÜNÜN maçları (saat TSİ + kanal). Her bilgi iki kaynak. Amedspor kuralı (_otomatik 3b).
- SAYFA YAPISI (Buğra, 13 Ara 22:10 — aşağıdaki eski YAPI maddesinin yerine geçer): Bülten temel 3 sayfa (+ en çok 2 önemli olay sayfası, aşağıda): (1) kapak (master, hero "ozet") → (2) GÜNÜN ÖZETİ (başlık "Günün Özeti"): yalnız son günün sonuçları, tek sayfa (`bolum`, logolu satırlar; spor fark etmez: futbol, UFC, voleybol…) → (3) YAKINDA: önümüzdeki günlerin önemli maçları/olayları, tek sayfa (`bolum`; gün + saat TSİ + kanal). Ayrı "Dünün Özeti/Günün Menüsü" ayıracı, eski günlerin skor tablosu ve tekil maç önü sayfası YOK.
- ÖNEMLİ OLAY SAYFASI (Buğra, 13 Ara 22:30): yalnız çok önemli olaylar (derbi, Türk takımının finali, tarihi an…) carousel'e kendi sayfasıyla girer; en çok 2. Sıra kaydırma akışına göre: kapak → Günün Özeti → (özetteki önemli sonucun sayfası: `type:"kapak"` skor sayfası) → Yakında → (yakındaki önemli olayın sayfası: `type:"bugun"`). 3 temel sayfa her gün var; özel sayfalar yalnız gerektiğinde.
- KAPAK MANŞETİ SABİT (Buğra, 13 Ara 22:20): title her gün "SPOR GÜNDEMİ"; günün içeriği yeşil hero_label satırında ve olay kartlarında.
- KAPAK (Buğra, 13 Ara 21:55): `{"type":"master","kose":"bulten","hero":"ozet","title":<genel manşet>,"hero_label":..,"events":[{logos[],label,t,d}×≤5],"ticker":{..}}` — tek maç skoru kapak olmaz. Bölümler (`bolum`) her satırda logo + label + d ile dolu; gün içinde paylaşılan hikâyelerin içerikleri Bülten'e girer.
- YAPI (spec "pages"; 4–9 sayfa):
  1. `{"type":"kapak"}` — GECE MANŞETİ: dünün en çarpıcı sonucu metalik dev skorla. Alanlar: tag, comps[], kicker (tarih), title (TEK SATIR, ör. "DÜN GECE SÜPER LİG"), home, away, score, goals[], ticker {time,label,text,crests[]} = bugünün büyük maçı (yeşil şerit).
  2. `{"type":"bolum","ton":"skor","baslik":"Gündem Raporu","icerik":[{"t":..,"logo":[..]}]}`
  3. `{"type":"dun"}` — skor tabelası: title, sub, week, tag, comps, matches[{h,a,s,hg[],ag[]}] (sayfa başına en çok 4; ilki manşet şeridi, "manset":false ile kapatılır). Branş başına ayrı sayfa olabilir.
  4. `{"type":"bolum","ton":"b","baslik":"Günün Menüsü","icerik":[...]}`
  5. `{"type":"bugun"}` — maç önü grafiği: kicker, title, home, away, time, info[[k,v]×4], more[{t,h,a,k}] (en çok 2).
  Sağ üst etiket = organizasyon (logo comps[] ile); zaman sözcüğü etikete yazılmaz. Başlıklar tek satır (CHECK_JS uyarısı = düzelt).
- Maç yoksa da çıkar: "Bugün maç yok" + haftanın takvimi (`compact`). Izgara boş kalmaz.
- Açıklama: PRENSIPLER 11 (giriş + sayfa başına emojili madde + 💬 soru).
- "… yayında" duyuru hikâyesi ATILMAZ (Buğra, 13 Ara).
- Büyük 4 ya da milli takım maçı varsa _otomatik › 5 "Maç sonu" kontrolünü planla.
- Yayın: yalnızca create_carousel_post. Log: seri "Arena Bülten", tur "post".

- KAPANIŞ SAYFASI (Buğra, 15 Ara 14:00 onayı): carousel'in SON sayfası her zaman `{"type":"son","name":"son","kose":"bulten","slogan":"…"}`. Slogan posta göre kısa, net, profesyonel tek satır (varsayılan: "Spor gündeminin akşam özeti."). Başka hiçbir alan değişmez. Örnek: docs/izgara/son-sayfa/son-bulten.jpg.
- AÇIKLAMA BİÇİMİ (Buğra, 15 Ara): 1. satır emojili başlık (tek cümle) → boş satır → açıklama paragrafı → boş satır → yalnız kaynak satırı.
- GÜNÜN DİĞER BAŞLIKLARI MADDE MADDE (Buğra, 30 Ara — kesin): açıklama paragrafı yalnız manşeti anlatır; günün diğer başlıkları düz yazıyla sıralanmaz, paragraftan sonra her biri ayrı satırda konuya uygun emojiyle madde olarak yazılır (ör. 🏀 Fenerbahçe Tarfin 76-72 Panathinaikos, üst üste 7. galibiyet / ⚽ Everton 0-0 Manchester City / 📅 Akşam: Anadolu Efes–Barcelona 20.30). Sıra: başlık → boş satır → manşet paragrafı → boş satır → emojili maddeler → boş satır → 💬 soru → boş satır → Kaynak satırı. HASHTAG YOK (Buğra, 16 Ara — kesin). Fotoğraf atfı açıklamaya yazılmaz (görselin kaynak satırında var).
- FOTOĞRAF (Buğra, 15 Ara): konunun en vurgulayıcı anının fotoğrafı aranır (PRENSİPLER › EN VURGULAYICI AN); kaynak yalnız görselin içinde (alt kaynak satırı) yazar; açıklamada tekrarlanmaz.
- KÜNYE YOK (Buğra, 15 Ara): Bülten sayfalarında birden fazla maç olduğu için künye bloğu kullanılmaz; az satırda satırlar büyür (bolum otomatik).

- FOTOĞRAF ZORUNLU (Buğra, 16 Ara): fotoğrafsız yayın yok sayılır; PRENSİPLER › FOTOĞRAF ZORUNLU adımlarını uygula (Commons 429 → doğrudan upload yolu, uzun bekleme, yayın saatine kadar dene).

- KAPAK = MANŞET MODU (Buğra, 18 Ara 2026 — "kapak sayfasıyla günün özeti çok benzer oluyor"; onay: "Manşet ve Ajanda olsun"). Bu madde önceki KAPAK/`hero:"ozet"` maddelerinin yerine geçer. Kapak artık liste DEĞİL, dergi kapağı:
  `{"type":"master","kose":"bulten","hero":"manset","date":..,"manset":{"kicker":"<organizasyon>","title":"<TEK SATIR manşet>","logos":[..],"skor":"2-1","alt":"<tek kısa cümle>"},"teasers":[{"logos":[..],"big":"<büyük rakam/kısa ifade>","t":"<tek cümle>"}×3],"ticker":{..},"foto":..,"foto_kaynak":..,"foto_alt":..}`
  - EN ÜST BAŞLIK HER ZAMAN "SPOR GÜNDEMİ" (Buğra, 18 Ara: "o başlıkta hep spor gündemi yazmalı. manşet detaylarda verilmeli"); günün manşeti onun altındaki etiket + manşet satırında.
  - FOTOĞRAF = MANŞET OLAYININ YERİ (Buğra, 18 Ara: "neden şenol güneş stadı görselde. maç orada mı oynandı?"): fotoğraf manşetteki maçın oynandığı stat/şehir olmalı; alt yazı dürüst (ör. "RAJKO MİTİĆ STADYUMU · BELGRAD").
  - Manşet = günün TEK en büyük olayı; manşet satırı HER ZAMAN TEK SATIR (Buğra, 18 Ara: "en üst başlık tek satıra sığsın"); punto uzunluğa göre otomatik küçülür, ~24 karakteri geçme.
  - SABİT MİZANPAJ (Buğra, 18 Ara: "görünümler, mizan hep aynı olmalı bu standart olsun"): etiket, manşet, skor satırı, "Bu sayıda" kartları, akşam şeridi her gün aynı yerde; yalnız içerik değişir. Kart sayısı her zaman 3.
  - Fotoğraf renkli ve net görünür (üst yarı): yüksek çözünürlüklü (≥ 2500 px orijinal), konuyla ilgili fotoğraf şart.
  - "Bu sayıda" kartları: Günün Özeti/Ajanda'dan 3 öne çıkan bilgi, her biri logolu; skor listesini kapakta tekrar etme (rakam, seri, istatistik gibi farklı açı).
  - Örnek: docs/izgara/bulten-manset/ornek-manset-kapak.jpg.
- "YAKINDA" → "AJANDA" (Buğra, 18 Ara): (GÜNCELLENDİ: bkz. SAYFA ADLARI — 3. sayfa artık "Spor Takvimi".)
- SAYFA ADLARI VE ZEMİNLER (Buğra, 18 Ara 2026): 2. sayfa `{"type":"bolum","ton":"skor","baslik":"Gündem Raporu","kicker":"<tarih aralığı>"}` — gece laciverti zemin; 3. sayfa `{"type":"bolum","ton":"ajanda","baslik":"Spor Takvimi","kicker":"FİKSTÜR"}` — marka yeşili zemin, koyu lacivert satırlar. Bu iki sayfada stat dokusu/fotoğraf yok; yerine vektör yayın dokusu (ışık hüzmesi, ince çizgi/nokta deseni, dış hatlı dev filigran "SKOR"/"FİKSTÜR", eğik vurgu bandı — Buğra, 18 Ara: "fazla düz kaldı… şık, profesyonel"). Örnek: docs/izgara/bulten-zemin/. "Günün Özeti", "Özet", "Skorbord", "Ajanda", "Yakında", "Önümüzdeki Günler" sayfa başlığı olarak kullanılmaz. SAYFA ADLARI KESİN (Buğra, 18 Ara gece): 2. sayfa "GÜNDEM RAPORU", 3. sayfa "SPOR TAKVİMİ" — başlığın son kelimesi (RAPORU / TAKVİMİ) Forkas yeşili. (Zemin notu eski; güncel çizim için GÖRSEL REVİZYON bölümüne bak.)
- ZEMİN = E6 "DEV TOPLAR" (Buğra, 18 Ara 2026: "e6 fena değil"): Özet ve Ajanda sayfalarına `"zemin":"E6"` yazılır (ton "skor"/"ajanda" ile birlikte). Mat gece laciverti (Özet) / koyu yeşil (Ajanda) zemin; futbol, basketbol, tenis, voleybol toplarının dev ince dış hatları kenarlardan taşar; yazı filigranı YOK; yalnız futbol kimliği YOK (çok sporlu). Örnek: docs/izgara/bulten-zemin/secilen-E6.jpg. Diğer seçenekler (A–G, E1–E5) docs/izgara/bulten-zemin/secenekler/ içinde; Buğra başka istemedikçe kullanılmaz.

## GÖRSEL REVİZYON (18 Ara gece — Buğra'nın brief'i; içerik mantığı ve spec alanları AYNI)
Spec yapısı değişmedi; aynı alanlar (label, t, d, logo) yeni çizimle basılır. `zemin` anahtarı artık gerekmez
(ton "skor"/"ajanda" kendi zeminini çizer: lacivert derinlik + ışık + E6 topları, varsa `foto` gri tonlu üst bölgede).
Örnekler: docs/izgara/bulten-editoryal/.
- KAPAK (manşet): yapı aynı. Tarih etiketi çerçeveli/hafif; "Bu sayıda" kutular yerine ince çizgili sütunlar, metalik rakam.
- 2. SAYFA "GÜNDEM RAPORU" (`"baslik":"Gündem Raporu"`, ton skor): ilk madde MANŞET BANDI (skor ise arma–dev skor–arma, değilse büyük başlık),
  diğerleri kutusuz yayın satırları (arma · org · "A – B" · detay · sağda dev skor).
  Madde sayısı azsa manşet bandı büyür, çoksa satırlar küçülür (6'ya kadar). Uzun isimde punto kendiliğinden küçülür.
  En önemli gelişme İLK madde olmalı.
- 3. SAYFA "SPOR TAKVİMİ" (`"baslik":"Spor Takvimi"`, ton ajanda, kicker FİKSTÜR): maddeler label'ın "·" öncesine göre GÜNLERE ayrılır (ör. "Bu akşam · Süper Lig 16. hafta");
  "bu …/bugün" günü yeşil vurgulu. Saat t'nin başından okunur ("20.00 · A – B"), dikey zaman çizgisi; ilk madde vurgulu.
  Kanal d alanında (TV ikonu yalnız kanal adı tanınırsa). Maç olmayan etkinlik (kura, F1, yüzme…) için t düz başlık olabilir.
- İSTEĞE BAĞLI yeni alanlar (eski spec'ler bozulmaz): `"buyuk"` (skor olmayan maddede sağda dev rakam/derece: "1:52.31", "P1", "REKOR"),
  `"onemli": true` (ajandada vurgulanacak madde), `"tur"` (ajanda etiketi: "KURA", "FİNAL", "YARIŞ").
- SAYAÇ/NUMARA YOK (Buğra, 18 Ara gece): "03 GELİŞME", "05 ETKİNLİK · 4 GÜN", "02 ETKİNLİK", "01/02/03" sıra numaraları gibi yazılar hiçbir sayfada kullanılmaz; "ETKİNLİK" varsayılan etiketi de yok.

## SADE MANŞET KAPAĞI (Buğra, 20 Ara: "spor gündemi… çok yazı olmuş… ortada 2 tane büyük kocaman yazı kargaşasını kaldıralım")
- Kapakta tek dev yazı: "SPOR GÜNDEMİ". Günün manşeti hemen altında, BÜYÜK HARF ama küçük punto (≤58px) ve farklı renkte; skor satırı onun altında.
- Fotoğrafın ortası boş kalır (stadyum görünür). ONAYLI: A — SPOR GÜNDEMİ beyaz, manşet yeşil (Buğra, 20 Ara). `manset_renk` verilmez; "ters" kullanılmaz.
- Eski iki dev yazılı düzen yalnız `"manset_stil":"buyuk"` ile. Önizleme: docs/bulten-sade/ (A ve B).
- NET SKOR (Buğra, 21 Ara: "şu 3-0 bulanık olmuş… yazılar net okunur olsun"): kapaktaki beyaz skor kutusunda gölge YOK (kapak.py `.ms .sk{text-shadow:none}`), skor 34px koyu lacivert; düz zemin üstündeki yazılara bulanıklaştıran gölge/parıltı verilmez.
