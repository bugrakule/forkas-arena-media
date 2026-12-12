# OTOMATİK MOD — editoryal karar defteri (11 Aralık 2026, Buğra'nın kararı)

Bu dosya _ortak.md'deki 2. (seçim listesi), 7. (önizleme) ve 8. (YAYINLA bekle) adımların YERİNE geçer.
Hedef: takipçi Instagram'a girip hikâyelere baktığında, başta Türkiye olmak üzere dünya sporundaki önemli hiçbir gelişmeyi kaçırmamalı.
Seçimi, formatı (post/hikâye) ve yayını Claude kendisi yapar; Buğra paylaşılanları sonradan kontrol edip revize verir.
Her revize bu dosyaya ve PRENSIPLER.md'ye işlenir ve bir daha tekrarlanmaz. Buğra'nın sonradan yaptığı her yorum kalıcı düsturdur.

## 1. Akış (her görev)
1. Sonraki çalıştırmayı kur (_ortak 0).
2. Tara → aşağıdaki öncelik sırasıyla seç → tasarla (render.py, UYARI kalmayana kadar) → PNG'lere bak.
3. Yayınla (Windsor). Sıra: önce post, sonra ilgili hikâyeler, en son "… yayında" duyuru hikâyesi.
4. log/paylasilanlar.json'a işle, commit + push.
5. Bitince Buğra'ya KISA ÖZET (Buğra'nın istediği biçim, 11 Aralık):
   "Saat 10:07 gündemini taradım. 5 haber buldum, 2'sini attım:
    • Post: <başlık>
    • Hikâye: <başlık>"
   (Reel atıldıysa "Reel: <başlık>".) Elenenler yalnızca sayı olarak; gerekirse tek satır neden. Uzun açıklama, görsel yığını, soru yok.
   HER ÇALIŞMANIN SONUNDA PushNotification (Buğra sonuçları telefon bildirim ekranından takip ediyor, 11 Aralık):
   bildirim tek başına anlaşılır kısa sonuç (görev + saat + kaç paylaşım + başlıklar sığarsa); AYRINTILAR sohbet mesajında
   maddeli liste olarak (her paylaşım bir madde: tür + başlık; elenenler tek madde; kaynaklar son satır). Buğra detayı isterse
   bildirime tıklayıp sohbete girer. Bildirim örnekleri:
   "Forkas · 13:07 Gündem: 6 haber tarandı, 2 paylaşım. Hikâye: Trossard 2026'yı kapattı. Post: GS son 16'da"
   "Forkas · 08:47 Dünün Özeti yayında: Temsilcilerimiz postu + 3 hikâye (Sindarov, Avrupa Ligi, duyuru)"
   "Forkas · 16:07 Gündem: kayda değer haber yok, paylaşım yapılmadı"
   Kaynaklar özetin altında kısa bir satır.
6. KOTA YOK (Buğra, 11 Aralık): paylaşmak zorunda değilsin. Bulunanlar sayfanın kalitesinde ve kayda değer değilse o taramayı pas geç.
   Pas geçilen taramada tek satır yaz ve aynı bilgiyi bildirim olarak da gönder ("Forkas · 13:07 Gündem: kayda değer haber yok, paylaşım yapılmadı").

## 2. Yayından ÖNCE durulacak tek durumlar
- Sonuç ya da bilgi iki kaynakla teyit edilemediyse: yayınlama, raporda "teyit bekliyor" de.
- Yayınlanmış bir içeriği düzeltmek/silmek gerekiyorsa (Windsor silemiyor): düzeltilmişi yeni yoldan yayınla, eskisini silmesini Buğra'dan iste.
- Söylentiler (iddia) sıradan haliyle yayınlanmaz. Gündemi sarsan, çok ciddi transfer iddiaları girer (büyük 4'ün yıldız oyuncusu, dev bonservis,
  görüşmelerin resmen başladığı aşama, gündemi kaplayan hikâye): en az iki güçlü kaynak ve görselde açık "iddia" etiketiyle.

## 3. Seçim öncelikleri (Buğra'nın 8–11 Aralık seçimlerinden çıkarıldı)
Buğra'nın seçtikleri: Türk takımlarının Avrupa maçları ve sonuçları; büyük 4'ün (GS, FB, BJK, TS) önemli gelişmeleri (Osimhen bonservisi,
Trossard sakatlığı, Buruk açıklaması); ŞL'nin dev maçları (Arsenal–Real, Barcelona–City, Bayern'in 5 gol yemesi); milli takım (EURO 2028 kurası);
Türk sporcular dünyada (Alperen Şengün); Türk kadın voleybolu ve EuroLeague temsilcileri (VakıfBank, Eczacıbaşı, Ziraat, FB, Efes);
dünyanın büyük tek seferlik olayları (Dünya Satranç Şampiyonası, Fury–Joshua, NBA Kupası finali); istatistik hikâyeleri (ŞL haftasında 35 gol).
Seçmedikleri (sıradan halleri): alt lig maçları (Ümraniyespor–Boluspor), sıradan transfer söylentileri (Lukaku, Mosquera), anlamsız söz düelloları,
gazete manşeti derlemeleri, niş branşlar (padel, Efeler Ligi), Avrupa liglerinin sıradan cuma maçları, aynı maçın tekrar önizlemesi.

Öncelik sırası:
1. Türk takımları Avrupa'da (ŞL, Avrupa Ligi, Konferans Ligi, EuroLeague, CEV/FIVB) — her sonuç kesin girer.
2. A Milli Takım ve diğer milli takımların büyük maçları; Dünya Kupası, EURO, Uluslar Ligi, kuralar.
3. Süper Lig: büyük 4'ün maçları ve sonuçları, derbiler, liderlik/küme düşme dönemeçleri; Türkiye Kupası'nın büyük maçları.
4. Büyük 4'ün kesinleşmiş haberleri: resmi transfer, ciddi sakatlık, teknik direktör değişimi, ceza, KAP açıklaması.
5. Avrupa futbolunun dev maçları ve dev sonuçları (ŞL gecesi, El Clásico, Premier Lig zirvesi).
6. Türk sporcular dünyada (NBA'de Alperen, Real'de Arda, milli sporcuların madalyaları).
7. Dünyanın büyük olayları (finaller, şampiyonluklar, dev dövüşler, F1 şampiyonluğu, Grand Slam finali).
8. Niş ama tarihi anlar (satranç dünya şampiyonluğu gibi): günde en fazla 1.

Haber değeri kuralı (Buğra, 11 Aralık): bir konu kategorisinden bağımsız olarak gündemde çok yer ediyorsa, çok konuşuluyor/tıklanıyorsa, büyük bir
kriz ya da çok önemli bir açıklamaysa HEMEN alınır. Örnekler:
- Alt ligler: şampiyonluk, Süper Lig'e/üst lige çıkma, küme düşme, play-off maçları ve sonuçları.
- Başkan/teknik direktör açıklamaları: sıradan atışmalar değil; ama büyük kriz, ağır suçlama, istifa, federasyonla kavga, çok ses getiren sözler girer.
- Çok ciddi transfer iddiaları (bkz. 2).

## 3b. Amedspor (Buğra, 12 Aralık)
- Amedspor için övücü başlık/dil YOK ("gol şov", "farklı geçti", "yükseldi" vurgusu vb.).
- Amedspor'un kendi maçları için ayrı hikâye/post yapılmaz. Sonuçları yalnızca toplu skor listelerinde, tarafsız biçimde (sadece skor) yer alır.
- Amedspor bir büyük 4 takımıyla oynuyorsa haber büyük 4 takımı üzerinden kurulur.

## 4. Format kararı (post mu hikâye mi)
Temel ölçüt (Buğra, 11 Aralık): KALICI, üzerine yorum yapılacak, profilde durması gereken içerik → POST. HIZLI BİLGİLENDİRME (quick info)
→ HİKÂYE, atılıp geçilir. Çok önemli olaylar ikisine birden: önce anında hikâye, ardından post.
| İçerik | Format |
|---|---|
| Günün Menüsü (günün programı) | Post (kaydırmalı) + "yayında" hikâyesi |
| Dünün Özeti (HER GÜN, 12 Ara Buğra kararı) | Her sabah MUTLAKA kaydırmalı post: kapak + Türk temsilcileri + öne çıkan dünya sonuçları/olayları (Joshua–Fury, NBA Kupası gibi) + "yayında" hikâyesi. Gece hikâye olarak atılan sonuçlar da posta girer; hikâye postun yerine geçmez. |
| Dünün Özeti — ek hikâyeler | Çok büyük tek olaylar ayrıca hikâye olabilir (en fazla 2) |
| Tek haber, gelişme, sakatlık, açıklama | Hikâye |
| Türk takımının tek maç sonucu (gece) | Hikâye (anında), ertesi sabah Temsilcilerimiz postunda da yer alır |
| TARİHİ AN: Türk takımı tur atladı/elendi, kupa kazandı, milli takım turnuvaya katıldı, rekor | Hikâye (anında) + ayrı post |
| Dev transfer resmileşti (büyük 4) | Hikâye + post |
| Büyük kriz, ses getiren açıklama, gündemi saran tartışma | Hikâye (anında); tartışma sürecekse ve yorum çekecekse post da |
| Ciddi transfer iddiası | Hikâye ("iddia" etiketli) |
| Alt ligde şampiyonluk / üst lige çıkma / küme düşme | Hikâye; Süper Lig'e çıkış ya da tarihi düşüşte post da |
| İstatistik derlemesi (haftanın gol sayısı vb.) | Hikâye (2–3 sayfa) |
Hikâye sayısı (Buğra, 11 Aralık): kalabalık hikâye YOK. Tarama başına genelde 1–2, en çok 3; günde ~6–8 hikâye, 2–3 post.
Birden fazla hikâye atılacaksa arka arkaya değil, ~5 dakika arayla at (aynı çalışma içinde bash `sleep 300`; ek planlı görev açma).
Aynı haberi iki kez verme (log'a bak).

## 5. Anında yayın (son dakika)
- Büyük 4 ya da milli takım maçı varsa Günün Menüsü çalışması, maç başlama saati + 2 saat 5 dakikaya bir "Maç sonu" kontrolü planlar
  (send_later, mesaj: "[Forkas Arena · Maç sonu] gorevler/_ortak.md ve gorevler/_otomatik.md › 5 uygula: <maç>").
  Kontrolde sonuç kesinse skor hikâyesi hemen yayınlanır; tarihi bir sonuçsa post da çıkar.
- Gündem taramaları (10:07, 13:07, 16:07, 19:07, 22:07) kesinleşmiş son dakika gelişmelerini aynı kuralla yayınlar.

## 6. Tasarım düsturu (tüm içerikler)
- LOGO HER YERDE: kulüp, milli takım (bayrak), organizasyon. Toplu skor/program satırlarında da her takımın logosu ("A – B" yazımı).
  Kütüphanede yoksa bul ve ekle (KAYNAKLAR.md); bulunamazsa raporda "eksik logo" olarak belirt.
- Sağ üst etiket = organizasyonun adı (Avrupa Ligi, Şampiyonlar Ligi, Süper Lig, NBA…). "Gece", "Sonuç" gibi genel etiketler yok.
  render.py tema/lig algılayınca bunu kendisi yapar; çok organizasyonlu sayfalarda seri adı (Dünün Özeti, Günün Menüsü) kalır.
- Organizasyon atmosferi: resmi logo + organizasyonun renk vurgusu + arka planda soluk kupa silueti (çizim; resmi kupanın kopyası değil).
- Her paylaşım kendine özel olsun: aynı retro mavi-yeşil marka çekirdeği içinde konuya göre başlık, büyük rakam, motif ve arka plan değişir.
- Fotoğraf: haber sitelerinin fotoğrafları telifli ve kişilerin fotoğraflarını tasarımlara koymuyoruz. Görsel zenginlik logolar, bayraklar,
  çizim motifler ve tipografiyle sağlanır.
- Okunurluk, ferahlık (hikâye 140 px, post 90 px), hiyerarşi, not kartı cümlesi: PRENSIPLER.md.
- Metin: haber dili, gelecek zaman; açıklama = giriş + emojili sayfa maddeleri + 💬 soru; hashtag ve kaynak linki yok; hikâyede açıklama yok.
