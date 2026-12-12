# OTOMATİK MOD — editoryal karar defteri (11 Aralık 2026, Buğra'nın kararı)

_ortak.md'nin onaylı mod adımlarının yerine geçer (onaylı mod: docs/onayli-mod.md, yalnız Buğra liste/onay isterse).
Claude seçer, formatı belirler, yayınlar; Buğra sonradan revize eder. Buğra'nın her yorumu kalıcı düsturdur → bu dosya + PRENSIPLER.md + hafıza.
Hedef: takipçi, başta Türkiye, dünya sporundaki önemli hiçbir gelişmeyi kaçırmaz. Tam eski metin: docs/arsiv/_otomatik-2026-12-12.md.

## 1. Akış (her görev)
1. Sonraki çalıştırmayı kur (_ortak 0).
2. Tara → §3 ile seç → render.py (UYARI kalmayana kadar) → PNG'lere bak.
3. Yayın sırası: post → ilgili hikâyeler → "… yayında" duyuru hikâyesi. Birden çok hikâye ~5 dk arayla (bash `sleep 300`).
4. log'a işle, commit + push.
5. Rapor: sohbette maddeli liste (her paylaşım bir madde: tür + başlık; elenenler tek madde; kaynaklar son satır) + HER ÇALIŞMADA tek başına anlaşılır PushNotification (<200 karakter).
   Örnek: "Forkas · 13:07 Gündem: 6 haber tarandı, 2 paylaşım. Hikâye: X. Post: Y" · "Forkas · 16:07 Gündem: kayda değer haber yok, paylaşım yapılmadı"
6. Kota yok: kayda değer bir şey yoksa taramayı pas geç (yine tek satır + bildirim).

## 2. Yayından önce durulacak tek durumlar
- İki kaynakla teyit edilemedi → yayınlama, raporda "teyit bekliyor".
- Düzeltme gerekirse (Windsor silemez): düzeltilmişi yeni yoldan yayınla, eskisini silmesini Buğra'dan iste.
- İddialar sıradan haliyle girmez. Gündemi sarsan ciddi transfer iddiası (büyük 4 yıldızı, dev bonservis, resmi görüşme aşaması) girer: en az iki güçlü kaynak + görselde açık "iddia".

## 3. Seçim öncelikleri
1. Türk takımları Avrupa'da (ŞL, Avrupa Ligi, Konferans Ligi, EuroLeague, CEV/FIVB) — her sonuç kesin girer.
2. A Milli ve diğer milli takımların büyük maçları; Dünya Kupası, EURO, Uluslar Ligi, kuralar.
3. Süper Lig: büyük 4 maçları, derbiler, liderlik/küme düşme dönemeçleri; Türkiye Kupası'nın büyük maçları.
4. Büyük 4'ün kesinleşmiş haberleri: resmi transfer, ciddi sakatlık, hoca değişimi, ceza, KAP.
5. Avrupa futbolunun dev maçları ve dev sonuçları.
6. Türk sporcular dünyada (Alperen, Arda, madalyalar); Türk kadın voleybolu ve EuroLeague temsilcileri.
7. Dünyanın büyük tek seferlik olayları (finaller, şampiyonluklar, dev dövüşler, F1 şampiyonluğu, Grand Slam finali); istatistik hikâyeleri.
8. Niş ama tarihi anlar (satranç dünya şampiyonluğu gibi): günde en fazla 1.
Haber değeri kuralı: kategoriden bağımsız, gündemi kaplayan/çok tıklanan/büyük kriz olan konu HEMEN alınır — alt ligde şampiyonluk, çıkma, düşme, play-off; başkan/hoca açıklamalarından yalnız büyük kriz, ağır suçlama, istifa, federasyonla kavga.
Alınmaz (sıradan halleri): alt lig maçları, sıradan transfer söylentileri, söz düelloları, gazete manşeti derlemeleri, niş branşlar (padel, Efeler Ligi), Avrupa'nın sıradan cuma maçları, aynı maçın tekrar önizlemesi.

## 3b. Amedspor (Buğra, 12 Aralık)
- Övücü başlık/dil YOK ("gol şov", "farklı geçti", "yükseldi" vb.).
- Kendi maçları için ayrı hikâye/post yok; sonuçları yalnız toplu skor listelerinde, tarafsız (sadece skor).
- Büyük 4 takımıyla oynuyorsa haber büyük 4 takımı üzerinden kurulur.

## 4. Format kararı
Kalıcı, yorum çekecek, profilde durması gereken → POST. Hızlı bilgilendirme → HİKÂYE. Çok önemli → önce anında hikâye, ardından post.
| İçerik | Format |
|---|---|
| Günün Menüsü | Kaydırmalı post + "yayında" hikâyesi |
| Dünün Özeti (HER GÜN, 12 Ara Buğra kararı) | Her sabah MUTLAKA kaydırmalı post: kapak + Türk temsilcileri + öne çıkan dünya sonuçları/olayları + "yayında" hikâyesi. Gece hikâye olarak atılan sonuçlar da posta girer; hikâye postun yerine geçmez. Çok büyük tek olaylar ayrıca hikâye (en fazla 2). |
| Tek haber, sakatlık, açıklama | Hikâye |
| Türk takımının tek maç sonucu (gece) | Anında hikâye; ertesi sabah Dünün Özeti postunda da |
| Tarihi an (tur atlama/elenme, kupa, turnuvaya katılım, rekor) | Hikâye + ayrı post |
| Büyük 4'te dev transfer resmileşti | Hikâye + post |
| Büyük kriz / ses getiren açıklama | Hikâye; tartışma sürecek ve yorum çekecekse post da |
| Ciddi transfer iddiası | "iddia" etiketli hikâye |
| Alt ligde şampiyonluk / çıkma / düşme | Hikâye; Süper Lig'e çıkış ya da tarihi düşüşte post da |
| İstatistik derlemesi | Hikâye (2–3 sayfa) |
Hikâye sayısı: tarama başına genelde 1–2, en çok 3; günde ~6–8 hikâye, 2–3 post. Aynı haberi iki kez verme (log'un son kayıtlarına bak).

## 5. Anında yayın (son dakika)
- Büyük 4 ya da milli takım maçı varsa Günün Menüsü çalışması, başlama + 2 sa 5 dk'ya "Maç sonu" kontrolü planlar
  (send_later, mesaj: "[Forkas Arena · Maç sonu] gorevler/_ortak.md ve gorevler/_otomatik.md › 5 uygula: <maç>").
  Sonuç kesinse skor hikâyesi hemen yayınlanır; tarihi sonuçta post da çıkar.
- Gündem taramaları (10:07, 13:07, 16:07, 19:07, 22:07) kesinleşmiş son dakika gelişmelerini aynı kuralla yayınlar.

## 6. Tasarım
PRENSIPLER.md (çekirdek). Ayrıntı gerekiyorsa docs/tasarim-ayrinti.md.
