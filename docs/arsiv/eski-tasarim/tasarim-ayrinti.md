# Forkas Arena – tasarım ayrıntıları (tam metin, 12 Ara 2026 öncesi PRENSIPLER.md)

> Yalnız yeni şablon, yeni slayt türü ya da tasarım sorunu olduğunda oku. Çekirdek kurallar: PRENSIPLER.md.

Bu dosya bağlayıcıdır. Her post ve hikâye, kullanıcıya gösterilmeden önce aşağıdaki kontrol listesinden geçer.

## 1. Temel ölçüt
Kart **3 saniyede anlaşılmalı** ve kaydırırken durdurmalı. Okur bağlamı bilmiyor varsay: kart kendi başına anlam taşımalı.

## 2. İçerik prensipleri
1. **Her öğe beş soruya cevap verir:** Ne? Kim? Ne zaman (gün adı + tarih + saat)? Nerede? Neden önemli? Karşılaşmalarda ayrıca: **Hangi kanalda?**
2. **Çıplak sayı yok.** Her sayının birimi ya da etiketi olur: "8" değil "Salı 8 Aralık"; "34" değil "34 puan".
3. **Tarih her zaman gün adıyla:** "Salı 8 Aralık · 23.00 TSİ". Saat dilimi farklıysa açıkça yaz ("Las Vegas yerel saati").
4. **Bağlam cümlesi:** Maç ya da rakam neden önemli? (puan durumu, seri, rekor, ilk kez olan bir şey). Bağlam da kaynakta geçmeli.
5. **Kısaltma yok.** Turnuva ve takım adları açık yazılır (ŞL yerine Şampiyonlar Ligi). Yer darsa kısa ama herkesin bildiği ad (Rizespor) kullanılır.
6. **Kartta tek mesaj.** Kapak merak uyandırır ve ne vaat ettiğini söyler; her iç kart tek bir konu taşır.
7. **Yeterlilik:** Takvim içeriği haftanın/günün tamamını kapsar; "öne çıkanlar" yazıp yarım liste verme. Sığmıyorsa kartı böl.
8. **Kaynak ve doğruluk** RUNBOOK kurallarına göre (uydurma yok, iki kaynakla teyit, kaynak satırı).
9. **Ton:** tarafsız, enerjik, kısa cümleler. Ünlem ve abartı ölçülü.
10. **Haber dili:** gelecekteki olaylar kesin gelecek zamanla yazılır: "kazanırsa 12 puana çıkacak", "Atina'da sahaya çıkacak". Geniş zaman ("çıkar", "oynar") ve konuşma dili kullanılmaz; cümleler ajans haberi gibi net ve kısa.
11. **Açıklama metni (caption) — 9 Aralık 2026 kararı, tüm post ve Reels'te:** Yapılandırılmış açıklama yazılır:
   1) Giriş paragrafı: 1-2 cümle, merak uyandıran, haber dili (gelecek zaman).
   2) Sayfa sayfa rehber: carousel'deki her sayfanın başlığı emojiyle madde olarak, yanında tek satır özet (ör. "⚽ Temsilcilerimiz — GS deplasmanda 3-3"). Reels'te sahne/bölüm başlıkları aynı şekilde.
   3) Kapanış: okura tek soru (💬 ile).
   Paragraflar arasında boş satır. Emoji ölçülü: madde başına bir tane, konuya uygun (⚽🏀🎾🏎️🏐♟️🥊🎮🏆📊🔥). Hashtag YOK (8 Aralık 2026). Kaynak linki YOK (kaynaklar görselde). Hikâyelerde caption yok.
12. **Başlıklar tek satır hedeflenir:** başlığı kısa yaz (yaklaşık 25 karakter). render.py başlığı önce tek satıra sığdırır, olmazsa en fazla 2 satıra izin verir.

## 3. Tasarım prensipleri
1. **Hiyerarşi:** üst bilgi (marka + seri etiketi) → bağlam satırı (tarih/kapsam) → başlık → içerik → alt bilgi (kaynak, sayfa no, "Kaydır").
2. **İçerik yukarıdan başlar,** sayfayı dengeli doldurur. Dekor içerik alanını yemez; büyük dekoratif şekiller, metnin kaçmak zorunda kaldığı boş alanlar yok.
3. **Okunabilirlik:** gövde metni post'ta en az 32 px, ikincil bilgi (etiket, kaynak) en az 24 px; hikâyede +4 px. Yüksek kontrast (krem kâğıt zemin üzerinde lacivert/koyu metin).
4. **Başlık en fazla 2 satır;** satır içi taşma, kesilen yazı, üst üste binme yok.
5. **Renk kodu tutarlı:** turnuva/spor etiketleri her zaman aynı renk (render.py › COMP_COLORS).
6. **Carousel:** her kartta ilerleme noktaları; kapak ve iç kartlarda "Kaydır →", son kartta okura soru.
7. **Hikâye güvenli alanı:** üst ve alt 250 px'te önemli bilgi yok.
8. **Görsel malzeme:** yalnızca `pipeline/render.py`; fotoğraf, kulüp/lig logosu, yapay zekâ görseli yok.

## 3b. Görsel dil (v4 – retro maç programı, 7 Aralık 2026)
- Krem kâğıt zemin (#EFE6D2) ve ince baskı noktası dokusu; postta üst ve alt kenarda, hikâyede güvenli alanın hemen dışında mavi-yeşil forma çizgileri.
- Başlıklar Anton, büyük harf, Forkas mavisi, yeşil kaydırılmış gölge. Gövde Bitter; etiket ve üst bilgi Archivo Black.
- Bağlam satırı (kicker) hafif eğik lacivert etiket; seri etiketi üst bilginin sağında.
- Bilgi blokları dolgusuz ve kutusuz: yalnızca üstte 5 px lacivert çizgi; maddeler kesikli çizgilerle ayrılır. Beyaz dolgulu, dört kenarı çerçeveli kutu yok. Parlak gradyan, neon kenar, bulanık ışık yok.
- Büyük rakam, yeşil gölgeli lacivert disk içinde; birimi diskin altında yazılır.
- Maç kartı: solda saat (Anton) + gün, kesikli ayraç, sağda turnuva etiketi (renk kodlu kare), karşılaşma, yer/aşama.
- Bir kartta en fazla 4 maç kartı ya da 5-6 sıkı satır; fazlası yeni karta bölünür.
- Alt bilgi: kaynak solda, "Kaydır →" ve kare ilerleme işaretleri sağda.
- Arka plan çizimleri (render.py › arka_plan, kodla): "taktik" (tebeşirli saha + X/O + kesikli koşu okları), "defter" (kareli taktik defteri, spiral, kalem çizimi saha, kenardan görünen sarı/kırmızı kart), "tahta" (mıknatıslı taktik tahtası). Varsayılan "auto": slayt adına göre dönüşümlü. Çizimler düşük opaklıkta kalır, metnin okunmasını engellemez; fotoğraf kullanılmaz.

## 4. Yayına göndermeden önce kontrol listesi
- [ ] Her kart bağlamsız okunduğunda anlaşılıyor mu?
- [ ] Çıplak sayı, gün adı olmayan tarih, kısaltma var mı?
- [ ] Her öğede ne/kim/ne zaman/nerede/neden var mı? Karşılaşmalarda yayın kanalı var mı?
- [ ] Taşan, kesilen, üst üste binen ya da 24 px'ten küçük yazı var mı?
- [ ] Sayfa dengeli dolu mu, büyük boşluk kalmış mı?
- [ ] Kaynak satırı ve ilerleme noktaları her kartta var mı?

## 3c. İçeriğe özel dokunuş (9 Aralık 2026)
- Standart şablon temeldir; ama her içerik kendine özel bir dokunuş ister. Skor varsa tüm goller (oyuncu + dakika, penaltı (p)), maç kartında takım rozetleri, Türk takımının skoru vurgulu (sarı skor kutusu `tr: true`).
- Yeni slayt türü `goals` (`format: "story"` ile hikâye): matches [{h, a, s, hg[], ag[], tr}] — sayfa başına en çok 4-5 maç; fazlası 1/2, 2/2 diye bölünür.
- Kulüp logoları HER ZAMAN kullanılır (Buğra'nın kararı, 9 Aralık 2026). Logolar kodla çizilmez; gerçek dosya `brand/logos/<takim-slug>.png|svg` (ör. galatasaray.png, besiktas.png, man-city.png) olarak repoda durur, render.py `badge()` dosya varsa onu basar. Dosyası olmayan takım için geçici olarak `TEAM` renk rozeti çıkar ve önizlemede eksik logolar listelenir.
- Arka planda hakem kartı (defter) yazıyla çakışıyorsa `bg: "taktik"` kullan.
- Organizasyona özel arka plan (otomatik, comp/kicker'dan): Şampiyonlar Ligi → `sampiyonlar` (yıldızlı gece şeridi, ışık kuleleri, tribün kavisleri), Avrupa Ligi → `avrupa` (turuncu hız çizgileri), Konferans Ligi → `konferans` (yeşil dalga halkaları). UEFA amblemi/yıldızlı topu çizilmez; özgün motiflerdir.
- Maç kartlarında (story home/away, spotlight) takım logoları isimlerin yanında çıkar.
- Atmosfer sistemi (9 Aralık 2026): marka çekirdeği (krem kâğıt, mavi-yeşil forma şeritleri, Anton başlık, yeşil gölge) HER içerikte sabit; bağlama göre değişen katman = arka plan motifi + vurgu rengi (kicker etiketi ve şeritlerdeki ince çizgi) + varsa organizasyon logosu (başlık satırında). render.py THEME: sampiyonlar (lacivert, ŞL logosu), avrupa (turuncu), konferans (yeşil), superlig (kırmızı, tribün şeritleri), milli (kırmızı bayrak dalgası). Yeni lig/ülke eklendikçe THEME'e satır eklenir. Organizasyon logoları brand/logos/comp/ altında.
- DÜSTUR (9 Aralık 2026, kullanıcı kararı): Her paylaşım — hikaye, carousel sayfası, tek görsel — içeriğin ait olduğu ligin/organizasyonun temasıyla ve resmi logosuyla çıkar. Spec'te her slayta `comp` (veya kicker'da lig adı) yazılır ki tema otomatik seçilsin. Logo dosyası brand/logos/comp/<tema>.(svg|png) varsa başlık satırına otomatik girer; yoksa tema (motif+renk) yine uygulanır ve eksik logo kullanıcıya bildirilir. Logolar asla çizilmez. Karışık ligli sayfalarda (ör. günün menüsü spor sayfaları) genel marka teması kalır.
- OKUNURLUK (9 Aralık 2026, kullanıcı kararı — tüm içeriklerde):
  * Sıkışıklık yok: satır aralığı gövde metinde en az 1.35–1.5, bloklar arasında nefes payı. Sığmıyorsa yazı/satır azaltılır, aralık daraltılmaz.
  * Anlamlı bölme: büyük sayı birimiyle birlikte okunur ("35" + "GOL, 9 MAÇ"), alttaki cümle "gol 9 maçta…" gibi yarım başlamaz; her metin bloğu kendi başına tam cümledir. Başlık, sayı ve cümleler anlam birimlerine göre bölünür, satır sonunda kelime/ifade koparılmaz.
  * Boş satır göstermeyiz (ör. 0-0 maçta "–" satırı yok).
- FERAHLIK STANDARDI (9 Aralık 2026, kullanıcı kararı — tüm hikâye ve postlarda):
  * Nefes payı: içerik bloğunun altında hikâyede en az 140 px, postta en az 90 px boşluk kalır. render.py bunu ölçer; "sıkışık" UYARISI çıkarsa aralık daraltılmaz, öğe/satır çıkarılır.
  * Hikâye iskeleti (maç sonucu): üstte TEK etiket (kicker) + başlık + takımlar ve skor kutusu + çeyrek/set şeridi + en fazla 2 satırlık TEK cümle. Bilgi satırı (info) ancak nefes payı izin verirse, en fazla 1 tane.
  * Etiket tekrarı yok: kicker varsa takımların üstünde ikinci bir lig etiketi gösterilmez.
  * Bloklar arası boşluk: başlık→takımlar 48 px, takımlar arası 22 px, şerit→cümle 48 px; gövde metninde satır aralığı 1.55.
  * Hikâyede takım adı 104 px; uzun adlar için kısaltma (ör. "Galatasaray" değil gerekiyorsa "GS") tercih edilmez, önce başka öğe çıkarılır.
  * Ayrıntı (öne çıkan oyuncular, sıradaki maç…) sığmıyorsa ikinci hikâyeye bölünür ya da carousel açıklamasına taşınır.
- HİYERARŞİ (9 Aralık 2026, kullanıcı kararı): Başlık, takımlar ve ek bilgi birbirinden görsel olarak AYRIŞMALI.
  * Başlık: Anton, büyük, yeşil gölgeli — sayfada bu stilde tek öğe başlıktır.
  * Takımlar/skor: SKORBORD — kutu/beyaz çerçeve YOK (kullanıcı beğenmedi); üst ve altta kalın lacivert çizgi, satırlar arası kesikli çizgi, üstte küçük lig etiketi (önünde kutucuk/işaret YOK); satırda logo + Archivo Black takım adı + Anton skor. Kaybeden takım SOLUK GÖSTERİLMEZ (kullanıcı kararı); kazanan yalnızca skorundaki yeşil gölgeyle ayrışır. Skor yoksa VS düzeni.
  * Ek bilgi cümlesi: çıplak paragraf DEĞİL; lacivert NOT KARTI (krem yazı, sol yeşil şerit, yeşil gölge).
  * Çeyrek/set şeridi skorbordun altında; kutusuz, hücreler dikey lacivert çizgiyle ayrılır.
  * Genel kural: zemin üstünde beyaz/krem kutu-çerçeve kullanılmaz; ayrım çizgi, renk ve yazı tipiyle yapılır.
- NOT KARTI CÜMLESİ (9 Aralık 2026, kullanıcı kararı): Her zaman kurallı, düzgün, kısa TEK cümle — özne + yüklem, en fazla ~10 kelime, nokta ile biter. Öznesiz ("Fransa şampiyonunu geçti"), yarım ya da devrik cümle yok. Örnek: "Ziraat, Fransa şampiyonunu 83 dakikada geçti."
- Etiketlerin (lig, grup, kicker) önünde renkli kutucuk/işaret kullanılmaz.
- KAPSAM (9 Aralık 2026, kullanıcı kararı): Buraya yazılan tasarım ve metin kuralları (ferahlık, hiyerarşi, kutusuz düzen, etiket kutucuğu yok, kaybeden soluk değil, not kartı cümlesi, lig teması/logosu, açıklama yapısı) post, carousel, hikâye ve Reels dahil TÜM paylaşımlar için geçerlidir. Şablonlar değişse ya da özel postlar yapılsa da bu genel kurallar aynen uygulanır.
- YAYIN ÖNBELLEĞİ: raw.githubusercontent birkaç dakika eski sürümü verebilir. Revize edilen bir görsel yayınlanacaksa yeni bir yola (ör. .../v2/dosya.jpg) kopyalanıp o yoldan yayınlanır.
- ÖZEL GÜNLER (10 Aralık 2026): Resmi tatil/bayram/önemli anma günlerinde günün ilk dakikalarında özel post + hikâye, ONAYSIZ (gorevler/ozel-gun.md, config/ozel-gunler.json). Önemsiz günlerde çıkılmaz. type "ozel"; temalar: milli (kırmızı dalga), bayram (geometrik yıldız motifi), yilbasi (skorbord ampulleri + kenarda konfeti), anma (sade çift çerçeve, gölgesiz başlık). Genel kurallar aynen geçerli.
- Günün Menüsü: hafta sonu ve resmi tatillerde 12:00, diğer günler 10:00.
- SİLME: Windsor.ai Instagram medyası silemiyor (instagram_manage_contents izni yok). Hatalı paylaşım Buğra tarafından Instagram uygulamasından silinir; düzeltilmiş sürüm yeni yoldan (v2) yayınlanır.

## OTOMATİK MOD VE TASARIM DÜSTURU (11 Aralık 2026)
- Seçim/format/yayın Claude'da: gorevler/_otomatik.md (öncelikler, post–hikâye tablosu, anında yayın, Buğra'nın seçim geçmişinden çıkan tercihler).
- Logo her yerde, toplu skor satırları dahil. Sağ üst etiket organizasyon adı ("Gece" gibi genel etiket yok). Organizasyon temasında soluk kupa silueti.
- Her paylaşım konuya özel; marka çekirdeği (retro mavi-yeşil) sabit. Haber fotoğrafı ve kişi fotoğrafı kullanılmaz (telif + kişi görüntüsü).

- Dünün Özeti her sabah kaydırmalı post olarak paylaşılır; yalnız hikâyeyle geçiştirilmez (Buğra, 12 Aralık 2026).
