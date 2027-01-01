# PERDE ARKASI — yeşil sütun (her gün 10:00, kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Perde Arkası] gorevler/_ortak.md ve gorevler/perde-arkasi.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 10:00.

Bilgi / tarih / hikâye ("biliyor muydun?"). Maç sonucuna bağlı DEĞİL. TASARIM v4 (Buğra onayı 13 Ara 16:55 — "premium sports documentary / archival", yeşil arşiv): `python3 pipeline/v4/tasarim.py --spec spec.json out/`. Sayfalar: `{"type":"perde_kapak", tag, comps[], kicker, year, line, stamp[3], crest, date, date_right, source}` + `{"type":"perde_ic", tag, kicker, title, match{h,a,s,note} (isteğe bağlı), items[[büyük,cümle]×4], source}`. Örnek: posts/onizleme-v4/05–06.
- MASTER KAPAK (Buğra, 13 Ara 17:02): carousel'in 1. sayfası `{"type":"master","kose":"perde", …}` — alanlar docs/kapak-sistemi.md §3. Sahne/doku/motif içeriğin sporuna göre seçilir.
- Konu öncelik sırası: (1) "bugün tarihte" — bugünün tarihine denk gelen büyük spor anı; (2) günün/haftanın gündemine bağlanan tarihî arka plan (derbi günü derbinin ilk maçı, final haftası eski finaller); (3) kuyruktan (config/perde-kuyruk.json) bir konu. Tüm sporlar; Türk sporu ağırlıklı ama dünya hikâyeleri de girer.
- Doğruluk: tarih/skor/isim iki kaynakla (UEFA/FIFA/TFF/federasyon arşivleri, ansiklopedik kaynaklar). Söylence ve doğrulanmamış anekdot yok.
- Sayfalar (2–3): 1) perde_kapak — year (yıl ya da kilit rakam), line (kurallı tek cümle), date ("TARİH · ŞEHİR"); 2) perde_ic — title (kısa yer/olay adı, TEK SATIR), kicker (organizasyon), items 4 [büyük etiket, tek cümle]; isteğe bağlı 3. sayfa ikinci perde_ic.
- Açıklama: PRENSIPLER 11 (giriş + sayfa başına emojili madde + 💬 soru).
- Kuyruk: her çalışmada kuyruğu en az 7 konuda tut; kullanılanı "kullanildi": tarih ile işaretle. Aynı konu 90 gün içinde tekrar edilmez (log'a bak).
- Yayın: create_carousel_post. Log: seri "Perde Arkası", tur "post".

- KAPANIŞ SAYFASI (Buğra, 15 Ara 14:00 onayı): carousel'in SON sayfası her zaman `{"type":"son","name":"son","kose":"perde","slogan":"…"}`. Slogan posta göre kısa, net, profesyonel tek satır (varsayılan: "Büyük anların bilinmeyen hikâyeleri."). Başka hiçbir alan değişmez. Örnek: docs/izgara/son-sayfa/son-perde.jpg.
- AÇIKLAMA BİÇİMİ (Buğra, 15 Ara): 1. satır emojili başlık (tek cümle) → boş satır → açıklama paragrafı → boş satır → yalnız kaynak satırı. HASHTAG YOK (Buğra, 16 Ara — kesin). Fotoğraf atfı açıklamaya yazılmaz (görselin kaynak satırında var).
- FOTOĞRAF (Buğra, 15 Ara): konunun en vurgulayıcı anının fotoğrafı aranır (PRENSİPLER › EN VURGULAYICI AN); kaynak yalnız görselin içinde (alt kaynak satırı) yazar; açıklamada tekrarlanmaz.
- SAYFAYI ETKİN KULLAN (Buğra, 15 Ara): Olay künyesi (tarih, yer, organizasyon, aşama, maç, skor) görselde etiketli olarak yer alır; boş alan kalmaz. Üst etiket yalnız organizasyon adı (ör. "UEFA Kupası"), "Arşiv" yazılmaz.

- FOTOĞRAF ZORUNLU (Buğra, 16 Ara): fotoğrafsız yayın yok sayılır; PRENSİPLER › FOTOĞRAF ZORUNLU adımlarını uygula (Commons 429 → doğrudan upload yolu, uzun bekleme, yayın saatine kadar dene).
- FOTOĞRAFSIZ YAYIN YOK (Buğra, 16 Ara — kesin): bu seride fotoğrafsız yayın hiçbir koşulda yapılmaz. Saat geldiğinde foto yoksa: (1) konuyu, fotoğrafı bulunan başka bir kuyruk konusuyla değiştir; (2) o da yoksa yayını erteleyip denemeye devam et ve Buğra'ya bildir. Bir sonraki günün konusunun fotoğrafı bir gün önceden indirilip brand/foto/ altına konur.
- BUĞRA'NIN KONULARI (16 Ara): Buğra'nın verdiği konular kuyrukta `"bugra_istegi": true` ile işaretlenir ve öncelik sırasının en başına geçer ("planlanan" tarihi varsa o gün kullanılır). Fotoğrafı bir gün önceden indirilir.
- HAZIR ONAYLI POST (16 Ara): çalışma anında posts/<bugün>/perde-arkasi/ONAYLI.txt varsa yeni konu hazırlanmaz; klasördeki görseller ve caption.txt olduğu gibi yayınlanır, kuyrukta konu "kullanildi" işaretlenir.
- ALT BANT (Buğra, 19 Ara): kapağın alt imza bandında "BİLİYOR MUYDUN?" yazısı OLMAZ; yalnız "@FORKASARENA · PERDE ARKASI".
- KAPAK SADE (Buğra, 23 Ara): kapaktaki `line` en çok ~8 kelimelik tek kısa cümledir (ör. "Steelers, son 22 saniyede Raiders'ı devirdi."); sans-serif (Inter) yazılır, tırnaklı (serif) font kullanılmaz. Ayrıntılar ikinci sayfaya (perde_ic) gider.
- KART BÜTÜNLÜĞÜ (Buğra, 23 Ara): perde_ic kart başlığı cümlenin konusunu özetler ve cümleyle birlikte okunur (ör. "SEKEN PAS" → "Bradshaw'ın pası … geri döndü."); kopuk tek kelime/kısaltma ("TD", "İLK") kullanılmaz. Kart metni de sans (Inter) yazılır.
- ETİKET (Buğra, 23 Ara): sağ üst etiket yalnız organizasyon adıdır ("NFL", "NBA", "SÜPER LİG"…), "… TARİHİ" yazılmaz; organizasyon logosu yanında, arkası transparan (beyaz kutu yok).

- HAZIR STOK (Buğra, 1 Oca 2027: "10 perde arkası, 10 dev ekran… önceden hazırla, planla, dursun"): tarihe bağlı hazır postlar posts/<tarih>/perde-arkasi/ altında ONAYLI.txt ile bekler (yukarıdaki HAZIR ONAYLI POST kuralı uygulanır). Plan: docs/hazir-stok.md. Stok bitmeden 3 gün kala Buğra'ya yeni stok hazırlanıp hazırlanmayacağını bildir.
- FUTBOL AĞIRLIKLI (Buğra, 1 Oca 2027: "bir 10'ar daha üret, futbol daha ağırlıklı olsun"): Perde Arkası konularının yaklaşık %70'i futbol. Art arda iki futbol günü olabilir, ama organizasyon farklı olmalı (ör. Süper Lig → Dünya Kupası → Şampiyonlar Ligi); aynı lig/turnuva art arda gelmez. Diğer günler başka sporlar.
