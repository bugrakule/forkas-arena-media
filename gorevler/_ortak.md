# Ortak kurallar (tüm Forkas Arena görevleri)

Türkçe konuş. Görevler Buğra ile olan tek sohbette send_later hatırlatmalarıyla çalışır. Seçim, format ve yayın: gorevler/_otomatik.md (otomatik mod). Onaylı mod yalnız Buğra isterse: docs/onayli-mod.md.

**Token düsturu:** Yalnızca görevin gerektirdiği dosya/bölümü oku; tüm repoyu tarama. Uzun çıktıları filtrele (grep/jq/tail). Log'dan yalnız son kayıtları oku. İş bitince /compact öner.

0. **Önce bir sonraki çalıştırmayı kur.** Görev dosyasındaki "Sonraki çalıştırma" kuralına göre `send_later` (`at`: `YYYY-MM-DDTHH:MM:00[Europe/Istanbul]`, initiation human_schedule). Mesaj: görev dosyasının üstündeki "Hatırlatma metni". Atlanırsa zincir kopar.
1. Repo: `/home/claude/forkas-arena-media`; yoksa `add_repo` (bugrakule/forkas-arena-media, push) + klon, varsa `git pull -q --ff-only`.
   Her görevde oku: bu dosya, _otomatik.md, görev dosyası, PRENSIPLER.md. Yalnız gerektiğinde: RUNBOOK.md, config/seriler.json, docs/tasarim-ayrinti.md, brand/logos/KAYNAKLAR.md.
   Log'u tamamen okuma: `jq -c '.paylasimlar[-15:]' log/paylasilanlar.json` (ya da tarihle grep).
2. Teyit: her bilgi açılan bir kaynak sayfasında açıkça geçer; önemli bilgi iki kaynakla. Uydurma yok. Maçta gün, saat (TSİ), kanal; kanal bulunamazsa yazma.
3. Metin: haber dili ve açıklama yapısı PRENSIPLER 10–11.
4. Görsel (v4, 13 Ara 16:55): postlar `pipeline/v4/tasarim.py --spec spec.json out/`, hikâyeler `pipeline/v4/hikaye.py spec.json out/`. UYARI (taşma / 2 satır) kalmayana kadar düzelt; çıktı JPG'lerine bakıp PRENSIPLER kontrolünü uygula. Eski render.py/izgara.py kullanılmaz. Etikete organizasyonu, comps[]'e logosunu yaz. Eksik logoyu KAYNAKLAR.md prosedürüyle ekle (önce GitHub açık repoları); eklenemeyeni raporda bildir.
5. Yayın: Windsor.ai (ToolSearch ile yükle), connector instagram, hesap 17841473778064797; post create_carousel_post (image_urls, caption), hikâye create_story (image_url), Reel create_video_post (video_url, cover_url, share_to_feed true, caption). Görsel linki https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol> (JPEG); aynı yolda dosya yeniden üretildiyse önbellek eskisini verir: commit SHA ile link kullan (main yerine `git rev-parse HEAD`). is_ai_generated gönderme.
6. log/paylasilanlar.json › paylasimlar'a ekle (tarih, saat, seri, tur, konu, dosya, media_id), commit + push.
7. Yapacak iş yoksa tek satır not + bildirim (_otomatik › 1.6); 0. adım yine yapılmış olmalı.
- DİL (Buğra, 17 Ara — kesin): Buğra'ya verilen her cevap, rapor ve bildirim TÜRKÇE yazılır; İngilizce cevap verilmez.

## LOGOSUZ / GÖRSELSİZ HİÇBİR ŞEY YOK (Buğra, 17 Ara 23:47 — KESİN)
"logosuz paylaşımların düzeni nasıl bozduğuna ve profesyonellik dışı olduğuna bak! logosuz görselsiz istemiyorum hiçbir şey"
- Post, bülten satırı, hikâye — her takım/kulüp satırında logo ZORUNLU. Bir satırda logo varken diğerinde yoksa hiza bozulur: kabul edilmez.
- Render öncesi spec'teki her takım için logo_uri kontrolü yap. Eksik varsa brand/logos/KAYNAKLAR.md "Eksik logo prosedürü" + Wikipedia yolu (upload.wikimedia.org/wikipedia/en/<md5[0]>/<md5[:2]>/<Dosya_adı>; dosya adını WebSearch ile bul, HEAD 200 ile doğrula) ile getir.
- Logo bulunamıyorsa o maç/satır YAYINA GİRMEZ (ya çıkar ya da yayını ertele ve Buğra'ya eksik logoları bildir). Kod rozeti / logosuz satır artık yok.
- Holding/şirket logosu kulüp logosu yerine kullanılmaz (Vakıfbank banka logosu ≠ VakıfBank SK).
- Hikâyelerde de görsel (fotoğraf ya da spora uygun sahne) olmalı; düz lacivert zeminli, logosuz hikâye atılmaz.

## ARKA PLAN NETLİĞİ (Buğra, 18 Ara)
"arka plan görsellerinin netlikleri biraz daha artmalı. biraz bulanık kalıyor"
- Bulanıklığın nedeni: fotoğraflar 960 px önizleme olarak indirilip hikâyede 2.7–3.6 kat büyütülüyordu.
- Fotoğraf HER ZAMAN yüksek çözünürlükte alınır: `python3 pipeline/foto_orijinal.py brand/foto/<ad>.json` (Commons 3840/2560/1920 px, sonra orijinal). Hedef: hikâyede (1080x1920) ve postta (1080x1350) büyütme ≤ 1.3.
- Render "UYARI: foto düşük çözünürlük" derse yayından önce yüksek çözünürlüklü sürümü indir; bulamazsan daha büyük çözünürlüklü başka bir fotoğraf seç.
- Hikâyede takım renkleri ve karartma katmanları fotoğrafı boğmaz (renk opaklığı ~.66); fotoğraf varken arkadaki büyütülmüş bulanık arma kullanılmaz.
- Fotoğraf seçerken ORİJİNAL çözünürlüğe bak (Commons dosya sayfasında "Original file (W × H)"): tercihen ≥ 2500 px genişlik. Commons'tan orijinalden büyük önizleme istemek sahte (sunucu büyütmeli) çözünürlük verir — `foto_orijinal.py` bunu yapmaz.
- Bilinen düşük çözünürlüklü arşiv fotoğrafları: kasimpasa-stadi (1280), marakana-belgrad (1024), gerrard-liverpool-2006 (1024) — tekrar kullanmadan önce daha büyük alternatif ara.

## HER GÖRSEL EN YÜKSEK KALİTEDE (Buğra, 19 Ara — KESİN)
"e hani arka planları hd yapıyorduk? bu da bulanık yine" · "her görselimiz her postta ve hikâyede olabildiği kadar kaliteli olmalı"
- Bulanıklığın kaynağı: lib/ armaları 139x181 px idi; maç hikâyesinin arkasındaki dev armalarda 5 kat büyütülüyordu.
- Artık kulüp armaları brand/logos/hd/ (700x700, football-logos.cc) — render.py logo_uri HD sürümü otomatik seçer. 179 kulüp hazır (tüm Süper Lig + Avrupa büyük ligleri).
- Yeni kulüp geldiğinde önce HD arma: `python3 pipeline/logo_hd.py <kategori> <slug> <lib adı>` (football-logos.cc/<kategori>/<slug>/). Ülke sayfası yoksa (Sırbistan, Hırvatistan…) lib/ sürümü kalır ve raporda söylenir.
- Yayından önce her görselde arma, fotoğraf ve doku kalitesini 1:1 kırpıp gözle kontrol et; büyütme > 1.3 olan hiçbir öğe yayına girmez (fotoğrafta foto_orijinal.py, armada logo_hd.py).
- Basketbol armaları (brand/logos/basket, 104–332 px) hâlâ düşük çözünürlüklü; daha büyük kaynak bulunana kadar küçük boyutta kullan.

## NET BAŞLIK (Buğra, 20 Ara: "galatasaraya geç şok mesela çok anlamsız. ucu açık, anlaşılmaz… galatasaraya son dakika şoku demek daha doğru")
- Başlık tek başına okunduğunda NE OLDUĞUNU söyler. Okur "ne geç? ne şok?" diye sormamalı.
- Yasak: ucu açık, eksik tamlamalı başlıklar ("Geç şok", "Büyük gece", "Tarihi an", "Fark attı" tek başına).
- Doğru kalıp: kim + ne oldu, bilinen spor deyimiyle. Örnekler:
  - ✗ "Galatasaray'a geç şok" → ✓ "Galatasaray'a son dakika şoku"
  - ✗ "Liverpool'da Gakpo gecesi" → ✓ "Gakpo Tottenham'ı tek başına yıktı"
  - ✗ "Samsun'da geç gol" → ✓ "Gaziantep 89'da puanı kurtardı"
- Gazete dili, kısa (≤ 4-5 kelime), ama anlamı tam. Yayından önce kendine sor: "Maçı bilmeyen biri bu başlıktan ne olduğunu anlar mı?"
- Manşet, hikâye başlığı, bülten kartı ve caption başlığı için geçerli.

**YAZILAR NET OKUNUR (Buğra, 21 Ara):** hiçbir görselde düz renkli kutu/rozet içindeki yazıya gölge (text-shadow) taşınmaz; gölge yalnız fotoğraf üstündeki yazıda okunurluk için kullanılır. Yayından önce skor, saat ve rakamlar yakınlaştırılıp netlik kontrol edilir.

**SORMA (Buğra, 22 Ara):** Rutin işlerde (yayın, düzeltme, yeniden deneme) Buğra'ya soru sorulmaz; kurala göre karar verilir, yapılır, raporlanır. Cevapsız kalan bir soru sonraki raporlarda tekrarlanmaz. Yalnız kurallarda açıkça onay istenen işlerde (ilk transfer dosyaları, Buğra'nın gördüğü bir postu değiştirme) sorulur.

**ETİKET VE YAZI DİLİ (Buğra, 23 Ara — tüm seriler):** Sağ üst etikette yalnız organizasyon adı yazılır ("NFL", "NBA", "SÜPER LİG"; "… TARİHİ" yok), yanında organizasyon logosu transparan arka planla (beyaz kutu yok). Kapak cümleleri kısa (~8 kelime) ve düz (sans, Inter) fonttadır; tırnaklı font kullanılmaz, ayrıntı iç sayfaya gider. Kartlarda başlık, altındaki cümlenin özetidir ve onunla birlikte okunur; kopuk kısaltma ("TD", "İLK") kullanılmaz.

**YASAKLI KİŞİ (Buğra, 23 Ara):** Hakan Şükür hiçbir seride konu, fotoğraf ya da örnek olarak kullanılmaz (Dev Ekran 012 bu yüzden değiştirildi).
