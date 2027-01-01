# Özel gün postu (resmi tatiller, bayramlar, önemli anma günleri)

GÜNCELLEME (Buğra, 31 Ara 2026 — kesin): özel gün paylaşımı OTOMATİK YAYINLANMAZ; hazırlanır, önizleme Buğra'ya gönderilir, onayından sonra yayınlanır (B aşaması onayla çalışır, send_later ile otomatik yayın kurulmaz). Tasarım eski render.py `ozel` DEĞİL, v4: `python3 pipeline/v4/hikaye.py spec.json out/` ve `{"type":"ozel","tema":"yilbasi|bayram|milli","kose","tag","kicker","ghost","number","unit","title","line"}` (örnek: posts/2027-01-01/ozel-gun/spec.json).

Kullanıcı kararı (10 Aralık 2026): Resmi tatil, bayram ve gerçekten önemli günlerde günün ilk dakikalarında o güne özel post çıkılır. **Onay SORULMAZ.** Önemsiz "dünya … günü" türü günlerde çıkılmaz. Liste: config/ozel-gunler.json ("post": true olanlar).

İki aşama, iki zamanlanmış çalışma:

## A) Hazırlık — özel günden bir önceki akşam 21:47
1. _ortak.md'nin repo/kurulum adımları. config/ozel-gunler.json'dan yarının kaydını al.
2. Tasarım: `type: "ozel"` (render.py), `bg` = kaydın teması (milli / bayram / yilbasi / anma). Dikkatli, özenli, yaratıcı; PRENSIPLER.md'deki bütün genel kurallar geçerli (ferahlık, hiyerarşi, kutusuz, etiket kutucuğu yok, kurallı tek cümle).
   - Alanlar: `date` (ör. "29 Ekim 2027"), `big` (yıl sayısı, saat vb.) + `big_label` ya da `motif: "yildiz"` (bayram), `title` (kutlama/anma cümlesi), `text` (kurallı tek cümle).
   - Spor sayfası dokunuşu: uygun olduğunda sporla bağ kur (yılbaşı "yeni sezon / ilk düdük", 19 Mayıs gençlik ve spor). Anma günlerinde (anma teması) şaka, spor esprisi, konfeti, yeşil gölge YOK; sade ve saygılı.
   - Siyasi yorum, taraf tutan ifade, gerçek kişi fotoğrafı YOK. Bayramlarda sade, kapsayıcı dil.
   - Yalnızca hikâye (format "story") üret.
3. Render, UYARI kalmayana kadar düzelt. Dosyalar: posts/<tarih>/ozel-gun/ — yayın için sürüm yolu kullan (raw önbelleği).
4. Commit + push. Buğra'ya bilgi amaçlı önizleme gönder: "Yarın 00:01'de otomatik yayınlanacak; değiştirmek istersen yaz." (Onay beklenmez.)
5. send_later ile yayın çalışmasını kur: özel günün kendi `saat`inde (çoğu 00:01; 10 Kasım 09:05), mesaj: "[Forkas Arena · Özel gün YAYIN] gorevler/ozel-gun.md B bölümünü uygula: <tarih>".

## B) Yayın — özel günün saati
1. Repo'yu çek; Buğra hazırlıktan sonra revize istediyse onu uygula.
2. YALNIZCA create_story (12 Ara ızgara kararı: günde tam 3 post; özel gün postu atılmaz). O günün Perde Arkası konusu uygunsa güne bağlanır. Açıklama: PRENSIPLER madde 11 yapısı ama kısa — 1-2 cümle + uygun tek emoji; soru zorunlu değil; hashtag/kaynak yok.
3. log/paylasilanlar.json'a ekle, commit + push. Buğra'ya tek satır bilgi.
4. Sıradaki "post": true günü bul; onun bir önceki akşamı 21:47 için hazırlık (A) çalışmasını send_later ile kur. Mesaj: "[Forkas Arena · Özel gün HAZIRLIK] gorevler/ozel-gun.md A bölümünü uygula: <sıradaki tarih>". Liste biterse yeni yılın resmi tatillerini (Diyanet takvimi) araştırıp config'e ekle, sonra kur.

## YIL ALMANAĞI — DURDURULDU (Buğra, 1 Oca 2027 akşam: "Almanak işini tamamen durduruyorum"). Almanak hikâyesi/videosu/Reels'i hazırlanmaz, önerilmez, paylaşılmaz. Aşağıdaki eski not yalnız arşiv içindir.

### (arşiv) YIL ALMANAĞI (Buğra, 1 Oca 2027)
- Yılbaşında yılın büyük spor etkinlikleri HİKÂYE olarak (post değil): `hikaye.py` → `"type":"almanak"` (örnek: posts/2027-01-01/almanak/spec.json).
- Türkiye'de yapılan etkinlikler `"tr": true` ile yeşil vurgulu. Her tarih iki kaynakla; kesinleşmeyen tarih yazılmaz.
- ONAYSIZ ATILMAZ: önizleme Buğra'ya, onay gelince paylaşılır.
