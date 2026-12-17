# Forkas Arena – çekirdek prensipler (bağlayıcı)

**ANA KURAL (Buğra onayı, 13 Ara 16:55):** Görsel referans = v4 sanat yönetimi — docs/v4-sanat-yonetimi.md ve posts/onizleme-v4/. Postlar: `pipeline/v4/tasarim.py --spec`; hikâyeler: `pipeline/v4/hikaye.py`. İçerik her gün yenilenir, sanat yönetimi sabit. Eski şablonlar (docs/onayli-tasarimlar/, izgara.py, render.py) yalnız arşiv.
- KÖŞE ADI: "BÜLTEN" (Arena Bülten değil) — başlıkta, tarih kutusunda, imzada (Buğra, 13 Ara 17:09).
- OKUNURLUK: üst üste / alt alta gelen yazılar arasında en az 18px boşluk; v4 CHECK_JS "çakışma" uyarısı kalmadan yayın yok (Buğra, 13 Ara 17:09).
- LOGOLAR: organizasyon logosu (UFC, Olimpiyat, UEFA, EuroLeague, FIFA, Grand Slam…) bulunan her yerde kullanılır; yoksa KAYNAKLAR.md prosedürüyle GitHub açık repolarından bul-çek-koy; hiç bulunamazsa koyma (Buğra, 13 Ara 17:10). Açık lisanslı görsel bulunursa tasarımda kullan (atıfla).
- ETİKETLER BAŞLIK SATIRINDA (Buğra, 13 Ara 19:55): ikincil etiketler (ARŞİV, tarih, GÜNÜN RAKAMI…) sağ üstte organizasyon etiketinin YANINDA durur (tasarim.hd chips); başlığın üstüne ayrı etiket satırı açılmaz.
- TEKRAR YOK (Buğra, 13 Ara 19:55): manşet, etiket, kicker, künye/şerit ve tarih bandı aynı bilgiyi tekrarlamaz (ör. manşette ve etikette "Derbi Arşivi", altında bir daha "FB–TS"). v4 CHECK_JS "tekrar" uyarısı kalmadan yayın yok. Her yeni post bu düsturla hazırlanır.
- HER SATIRDA LOGO (Buğra, 13 Ara 21:55): liste/özet satırlarında her takımın ve organizasyonun (UFC, FIVB…) logosu durur; voleybol kulüpleri dahil eksik logo unutulmaz (KAYNAKLAR.md prosedürü; bulunamazsa raporda bildir).
- SAYFAYI VERİMLİ KULLAN (Buğra, 13 Ara 21:55): yarısı boş sayfa yok; az satırda satırlar büyür ve blok ortalanır, çok satırda sayfa dolar (tasarim.bolum).
- BÜLTEN KAPAĞI GENEL (Buğra, 13 Ara 21:55): kapakta tek maçın dev skoru yok; genel manşet + küçük puntoda günün önemli olayları (logo, üst etiket, ana satır, ayrıntı) — kapak.py hero "ozet", alan events[].
- BÖLÜM BAŞLIKLARI (Buğra, 13 Ara 21:57): "Günün Özeti / Günün Menüsü" diğer sayfalarla aynı yazı sisteminde: Anton, BÜYÜK HARF, beyaz, tek satır, üstünde yeşil kicker.
- FOTOĞRAF: telifsiz havuzlardan (Unsplash, Pexels, Pixabay, Wikimedia) maça/olaya uygun arka plan fotoğrafı kullanılır (brand/foto/README.md); ağ izni yoksa Buğra'nın eklediği fotoğraflar.
- LOGO: yeşil zemin YÜZÜK gibi yuvarlak (brand/logo-yuvarlak.svg), kare değil (Buğra, 13 Ara 16:57).
- "… yayında" duyuru hikâyesi YOK (Buğra, 13 Ara 10:45): köşeler doğrudan post olarak çıkar.
- ARENA BÜLTEN YAPISI (Buğra, 13 Ara 10:45): ana kapak (tek satır "Arena Bülten" + açık tonlu Dünün Özeti / koyu tonlu Günün Menüsü panelleri; 01/02 numarası YOK) → 01 bölüm ayıracı → dünün haberleri → 02 bölüm ayıracı → bugünün maçları; her sayfada Kaydır + sayfa no. Ayrıntı: gorevler/arena-bulten.md.
- BAŞLIKLAR TEK SATIR (Buğra, tekrar hatırlattı 13 Ara 10:49): hiçbir başlık 2 satıra düşmez; sığmıyorsa kısalt ya da puntoyu küçült. ARKA PLAN HER ZAMAN VAR (saha/taktik çizimi vb. kaldırılmaz); yazılar ya dolu panellerde ya çizimden boş alanda durur, çizgiyle üst üste binmez; ferah, sıkışık değil (Buğra, 13 Ara 10:52). Yazılarda sisli/bulanık gölge (hale) YOK, yazılar keskin (Buğra, 13 Ara 10:55). ETİKET SABİT YERDE (Buğra, 13 Ara 10:59): sağ üstteki "Arena Bülten" yazısının hemen altında, sağa yaslı. Etikette yalnız organizasyon adı ("Süper Lig ve Premier Lig", "Kulüpler Dünya Şampiyonası"); "Dün gece / Bugün" gibi zaman önekleri YOK (başlık zaten söylüyor). Organizasyon logoları etiketin İÇİNDE; başlık satırında sağ üstte hep yalnız "Arena Bülten" durur. Takım logoları küçük de olsa her yerde kullanılır. FORKAS LOGOSU RENKLERİ SABİT (yeşil disk, mavi top, beyaz dikiş) — palet değişimi logoyu asla boyamaz.
- LOGO: yeşil zemin YÜZÜK gibi yuvarlak (brand/logo-yuvarlak.svg), kare değil (Buğra, 13 Ara 16:57).
- STANDART BAŞLIK (Buğra, 13 Ara 11:52–11:55) — TÜM köşelerde: sol üstte logo + FORKAS ARENA, hemen altında köşe adı (Arena Bülten / Dev Ekran / Perde Arkası); sağ üstte, AYNI SATIRDA, varsa etiket. Etikette yalnız organizasyon adı, zaman önekleri ("Dün gece", "Bugün") YOK; organizasyon logoları etiketin içinde. Köşe adı başka yerde tekrar yazılmaz. İkisi tek satır; aralarında EN AZ bir kelimelik (~80 px) boşluk korunur — sığmazsa etiket küçülür (izgara.py SIGDIR_JS).
- Fotoğraf: yalnız serbest lisanslı arşiv (Wikimedia Commons vb.); kaynak satırında fotoğrafçı + lisans (ör. "Fotoğraf: X / Wikimedia Commons, CC BY-SA 4.0"). Haber sitesi/ajans fotoğrafı yok, sahte/üretilmiş fotoğraf yok.


## İçerik
1. Kart 3 saniyede ve bağlamsız anlaşılır; kartta tek mesaj.
2. Her öğe: ne, kim, ne zaman (gün adı + tarih + saat TSİ), nerede, neden önemli; maçta yayın kanalı.
3. Çıplak sayı yok (birim/etiket), kısaltma yok (Şampiyonlar Ligi), takvimde yarım liste yok; sığmazsa kartı böl.
4. Uydurma yok; önemli bilgi iki kaynakla teyitli.
5. Ton tarafsız, kısa cümle, abartı ölçülü. Başlık ~25 karakter, tek satır hedef (en çok 2).
10. Haber dili: gelecek olay "-acak/-ecek"; geniş zaman ve konuşma dili yok.
11. Açıklama (post + Reels): 1–2 cümle giriş → her sayfa için emojili madde + tek satır özet → 💬 tek soru. Hashtag yok, kaynak linki yok. Hikâyede açıklama yok.

## Tasarım
GÜNCEL SON HÂL (Buğra, 13 Ara 01:10): docs/onayli-tasarimlar/ — Bülten mavi retro, Dev Ekran İsviçre stili, Perde Arkası Art Deco (+ Canva Perde Arkası), hikâyeler retro. Üreticiler: pipeline/izgara.py, pipeline/render.py. docs/marka-sistemi.md genel yönlendirme olarak kalır; onaylı görsellerle çelişirse onaylı görseller geçerlidir.

## Yayın
- Revize görsel yeni yoldan (v2) yayınlanır (CDN önbelleği). Windsor silemez; hatalıyı Buğra siler.
- Izgara/yayın planı: docs/izgara-plani.md (içerik ve saatler; renk/akım kararları geçersiz).

## Yayın öncesi kontrol
İçerik: bağlamsız anlaşılıyor mu · çıplak sayı/gün adsız tarih yok mu · 5 soru + kanal var mı · bilgiler iki kaynakla doğru mu. Tasarım: docs/marka-sistemi.md › 9 (Step 4 Quality Control) soruları.
- DEV EKRAN KONTRAST + LOGO (Buğra, 17 Ara): dev rakam üstte açık doku, beyaza düşen altta lacivert; künyeli düzende logolar 84 px ve kartlarla hizalı (gorevler/dev-ekran.md).
- TASARIM SİSTEMİ 2.0 (Buğra, 15 Ara): docs/tasarim-sistemi-2.md bağlayıcıdır — story güvenli alanı (üst 220 / alt 270 / yan 60 px; 16 Ara: yatayda tam genişlik), maç sonucunda kronolojik gol akışı (`events`), puan durumunda tek takım vurgusu yok (bölge işareti yalnız anlamı yazılıysa), üç köşe ortak DNA, profil ızgarası sırası.
- TÜRKÇE BÜYÜK HARF (Buğra, 15 Ara): büyük harfe çevirmede i → İ, ı → I (BEŞİKTAŞ, GAZİANTEP). Kodda `.upper()` yok, `tasarim.TR()` kullanılır; spec'e elle büyük harf yazarken de İ kullanılır; CSS text-transform yalnız lang=tr sayfada.
- GÖRSEL KULLANIMI ATLANMAZ (Buğra, 15 Ara): her paylaşımda konuya uygun telifsiz fotoğraf aranır (brand/foto/README.md, pipeline/foto_al.py) ve köşenin diline göre, boğucu olmadan kullanılır. Bulunamazsa raporda bildirilir.
- POSTA ÖZEL TASARIM (Buğra, 15 Ara): ekranlar uzaktan birebir aynı görünmek zorunda değil; yalnız yazı değiştirmek yetmez. Ortak DNA (logo/imza, kenar, tipografi, renk, alt imza) sabit kalır; kompozisyon, fotoğraf, motif (kupür/baskı/halter/kupa…), grafik ve vurgu öğesi içeriğe göre seçilir. Konunun kendine özgü bir görsel fikri (yer, nesne, an, rakamın grafiği) her postta aranır.
- FOTOĞRAF TÜM TÜRLERDE (Buğra, 15 Ara): fotoğraf yalnız kapakta değil, uygun düştüğü her post sayfasında (Günün Özeti, Yakında, önemli olay, Dev Ekran, Perde Arkası iç sayfa, bölüm) ve her hikâye türünde (sonuc, flas, macOnu, liste, arsiv, puan) kullanılabilir. Spec alanları: "foto", "foto_kaynak" (sayfa ya da hikâye düzeyinde). Ton köşeye göre otomatik: lacivert (Bülten/Gündem), soluk gri (Dev Ekran), sepya-yeşil (Perde Arkası/arsiv), tablo arkasında çok geride (puan). Okunurluk önce gelir; atıf kaynak satırına otomatik eklenir.
- SON SAYFA (Buğra, 15 Ara, revizyon): her carousel'in son sayfası sabit "son" sayfasıdır (tasarim.py `type: "son"`, `kose`: bulten|ekran|perde). Baskın TAKİP ET + @FORKASARENA + posta özel kısa, net, profesyonel tek satır (`slogan`; köşenin tüm konularını kapsayacak doğrulukta, ör. Perde Arkası "Büyük anların bilinmeyen hikâyeleri."). Altında tüm eylemler tek satırda, eşit sütunlarda simetrik rozet (daire içinde ikon, altında tek satır etiket): BEĞEN · YORUM YAP · KAYDET · PAYLAŞ · BİLDİRİMLERİ AÇ. Bülten sloganı köşeyi tarif eder: "Spor gündeminin akşam özeti." "Spor medyası" gibi tanım yok. Ortak dil: üst-sol logo başlığı, Anton + Inter, yeşil çizgi ikonlar, altta solda "FORKAS ARENA · <köşe>", sağda "via @forkasapp"; eylem daireleri ince bir rayla bağlı. Tipografi üç köşede birebir aynı: TAKİP ET Anton 230px, @FORKASARENA Anton 84px yeşil, slogan Inter 600 34px, aynı konumlar. Kompozisyon köşeye özgü (Bülten lacivert, Dev Ekran beyaz + lacivert blok, Perde Arkası yeşil arşiv; rozet/mühür yok). Örnekler: docs/izgara/son-sayfa/.
- AÇIKLAMA BİÇİMİ (Buğra, 15 Ara): 1. satır emojili başlık (tek cümle); boş satır; açıklama paragrafı; boş satır; yalnız kaynak satırı. HASHTAG YOK (Buğra, 16 Ara — kesin). Fotoğraf kaynağı yalnız görselin alt satırında yazar, açıklamada tekrarlanmaz (Buğra, 15 Ara).
- EN VURGULAYICI AN (Buğra, 15 Ara): fotoğraf konunun en çarpıcı anını göstermeli (kupa kaldırılışı, gol sevinci, nakavt…); yalnız mekân fotoğrafı son çare. Telif konusunda aşırı hassas olunmaz: serbest lisanslı havuzlar önce; o anın fotoğrafı orada yoksa başka kaynaklar da değerlendirilir, kaynak her zaman yazılır. Ajans filigranlı görseller (Getty, AA, Reuters, AP) kullanılmaz.
- AMEDSPOR (Buğra, 15 Ara): Amedspor'a özel içerik (Dev Ekran, Perde Arkası, tekil hikâye) hazırlanmaz. Puan durumu, toplu sonuç gibi tüm ligi kapsayan içeriklerde yer alabilir.
- SPOR/LİG ROTASYONU (Buğra, 15 Ara): Dev Ekran ve Perde Arkası art arda aynı lig/spordan olmaz; Süper Lig futbolu, NBA, EuroLeague, voleybol, F1, tenis, UFC, Avrupa ligleri vb. arasında dönüşümlü seçilir (log'daki son 2-3 konuya bakılır).
- KÜNYE BİLGİSİ (Buğra, 15 Ara): tarihi ya da belirli bir olayı anlatan postlarda (Dev Ekran, Perde Arkası) olayın tarihi, yeri, ligi/organizasyonu, sezonu, maçı ve skoru etiketli olarak görselde yer alır.
- ÜST ETİKET (Buğra, 15 Ara): sağ üstteki etiket yalnız lig/organizasyon adı + logosudur ("NBA", "Süper Lig", "UEFA Kupası"). "Tarihte", "Özel" gibi ek kelimeler yazılmaz.
- SAYFAYI ETKİN KULLAN (Buğra, 15 Ara): hiçbir post sayfasında büyük boş alan kalmaz. Boşluk varsa künye (etiketli bilgi hücreleri: tarih, yer, lig, sezon, stat, kanal, hakem, skor…) ile doldurulur; künye sayfada zaten yazan bilgiyi tekrarlamaz. Bülten'de künye kullanılmaz (birden fazla maç var); künye tek olay anlatan Dev Ekran ve Perde Arkası içindir. Şablonlar: tasarim.py `kunye` (Dev Ekran, açık zemin) ve `kunye_koyu` (Bülten/Perde, koyu zemin; `bolum` sayfasında `"kunye"` alanı).

## LOGO v2 (Buğra, 15 Ara 2026)
- A (rafine sembol) + B (yatay kilit) onaylandı. Sembol: brand/logo-yuvarlak.svg / logo.svg; kilit: brand/logo-kilit-acik.svg (açık zemin: lacivert-yeşil) ve brand/logo-kilit-koyu.svg (koyu zemin: beyaz yazı).
- Kilitte FORKAS ve ARENA eşit genişlikte, sol-sağ hizalı. Üretim: pipeline/logo_uret.py. Eski logo brand/arsiv/.
- KÖŞELİ LOGO YOK (Buğra, 15 Ara): logo her zaman yuvarlak; yeşil şerit topu her zaman sarar. Kare zeminli versiyon kullanılmaz (logo.svg de yuvarlak).

## KİŞİ ADLARI (Buğra, 15 Ara)
- Kişilerden samimi/ön adla söz edilmez ("Acun'un takımı" değil, "Acun Ilıcalı'nın takımı"). İlk anışta ad + soyad.
- Maç skorunda goller ayrı kutularda tekrar tekrar takım adıyla yazılmaz; zaman çizgisinde (events) toplu gösterilir.

## FOTOĞRAF ZORUNLU (Buğra, 16 Ara)
- Her postta (Bülten, Dev Ekran, Perde Arkası) ve mümkünse her hikâyede o ana ait ikonik GERÇEK fotoğraf kullanılır; doku/motif tek başına yeterli değildir.
- Commons API 429 verirse: (1) dosya adı biliniyorsa upload.wikimedia.org doğrudan yolu (md5) yavaş aralıklarla denenir, (2) `FOTO_DENEME=14` ile arka planda uzun bekleme, (3) yayın saatine kadar tekrar denenir. Fotoğrafsız yayın son çaredir ve raporda açıkça yazılır; fotoğraf bulununca Buğra'ya fotoğraflı sürüm önerilir.
- DEV EKRAN ve PERDE ARKASI (Buğra, 16 Ara — kesin): bu iki seride fotoğrafsız yayın HİÇ yapılmaz; foto yoksa konu fotoğrafı olan kuyruk konusuyla değiştirilir ya da yayın ertelenir. Ertesi günün konusunun fotoğrafı bir gün önceden indirilir.
- Bulunan fotoğraflar brand/foto/ havuzuna lisans JSON'uyla kaydedilir; sık kullanılacak isimler (oyuncular, stadyumlar) önceden havuza eklenir.

