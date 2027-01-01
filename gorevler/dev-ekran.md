# DEV EKRAN — beyaz sütun (her gün 14:00, tek görsel post)
Hatırlatma metni: `[Forkas Arena · Dev Ekran] gorevler/_ortak.md ve gorevler/dev-ekran.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 14:00.

Tek dev rakam + altında tek cümle. TASARIM v4 (Buğra onayı 13 Ara 16:55 — "luxury editorial sports magazine", beyaz kâğıt): `python3 pipeline/v4/tasarim.py --spec spec.json out/` ile `{"pages":[{"type":"ekran",...}]}`. Alanlar: no, date, tag, comps[], number (≤4 karakter), unit ["SATIR1","SATIR2"], range (mono, <br> olabilir), line, meta (<br>), crests[], timeline {label, goals[[dk,isim]], hot[a,b], hot_label} (yalnız dakikalı istatistikte; yoksa çıkar), source. Örnek: posts/onizleme-v4/04-dev-ekran.jpg.
- MASTER KAPAK (Buğra, 13 Ara 17:02): carousel'in 1. sayfası `{"type":"master","kose":"ekran", …}` — alanlar docs/kapak-sistemi.md §2. Sahne/doku/motif içeriğin sporuna göre seçilir.
- Rakam seçimi: son 24 saatin ya da günün gündemine bağlı, şaşırtıcı ve paylaşılmaya değer TEK istatistik (seri, rekor, dakika, yüzde, puan farkı, kariyer sayısı). Tüm sporlar; Türkiye önce. İki kaynakla teyitli; hesaplanan rakamda hesabı kaynaklardaki verilerle yap.
- (Eski alan açıklaması) number (en çok 4 karakter: "17", "%75", "38"), unit (2–3 kelime, iki satıra bölünür: "DAKİKADA 3 GOL"), line (kurallı tek cümle, ≤ ~12 kelime), meta (organizasyon · hafta <br> maç/olay), no (köşenin sıra numarası: log'daki son Dev Ekran no + 1, 3 hane).
- Açıklama: kısa — 1–2 cümle bağlam + 💬 soru; emoji 1–2; hashtag/kaynak linki yok.
- Yayın: create_image_post (image_url, caption). Log: seri "Dev Ekran", tur "post", no.

- KAPANIŞ SAYFASI (Buğra, 15 Ara 14:00 onayı): carousel'in SON sayfası her zaman `{"type":"son","name":"son","kose":"ekran","slogan":"…"}`. Slogan posta göre kısa, net, profesyonel tek satır (varsayılan: "Rakamların arkasındaki hikâye."). Başka hiçbir alan değişmez. Örnek: docs/izgara/son-sayfa/son-ekran.jpg.
- AÇIKLAMA BİÇİMİ (Buğra, 15 Ara): 1. satır emojili başlık (tek cümle) → boş satır → açıklama paragrafı → boş satır → yalnız kaynak satırı. HASHTAG YOK (Buğra, 16 Ara — kesin). Fotoğraf atfı açıklamaya yazılmaz (görselin kaynak satırında var).
- FOTOĞRAF (Buğra, 15 Ara): konunun en vurgulayıcı anının fotoğrafı aranır (PRENSİPLER › EN VURGULAYICI AN); kaynak yalnız görselin içinde (alt kaynak satırı) yazar; açıklamada tekrarlanmaz.
- YAYIN (15 Ara): kapanış sayfası eklendiği için Dev Ekran artık carousel: create_carousel_post (image_urls: ekran + son). Eski create_image_post maddesinin yerine geçer.
- ROTASYON (Buğra, 15 Ara): rakamın ligi/sporu bir önceki Dev Ekran'dan farklı olmalı; Amedspor'a özel içerik yok (PRENSİPLER). Doku: rakam dolgusu spora göre (`doku`: cim.jpg futbol, salon-basketbol.jpg basketbol, salon-voleybol.jpg voleybol; `doku_konum` ile kırpma).
- TARİHİ VE İKONİK RAKAM (Buğra, 15 Ara): sıradan güncel istatistik yerine akılda kalan, efsaneleşmiş rakamlar öncelikli (ör. McGrady 35 saniyede 13 sayı, Kobe 81, Cavaliers 2016 finalinde 1-3'ten dönüş). Güncel rakam ancak gerçekten tarihi/şaşırtıcıysa seçilir. Tarihli olaylarda yıldönümüne yakın olan tercih edilir.
- FERAHLIK (Buğra, 15 Ara): dev rakam ile sağdaki birim/aralık yazısı iç içe girmez; aralarında belirgin boşluk kalır (şablon: 2 haneli rakam 640px, yazılar x=700). Yeni düzenlemede bu boşluk korunur.
- KÜNYE (Buğra, 15 Ara): olay anlatan her Dev Ekran'da etiketli künye bloğu bulunur: `"kunye": [["Tarih",…],["Yer",…],["Lig",…],["Sezon",…],["Maç",…],["Skor",…]]` (2–6 hücre, 3 sütun; olaya göre "Aşama", "Organizasyon", "Oyuncu" gibi etiketler de olabilir). Künye varsa `meta` boş bırakılır (tekrar olmasın), sağ üstteki `range` künyede olmayan bir bilgi verir. Örnek: docs/izgara/kunye-ornek/.

- FOTOĞRAF ZORUNLU (Buğra, 16 Ara): fotoğrafsız yayın yok sayılır; PRENSİPLER › FOTOĞRAF ZORUNLU adımlarını uygula (Commons 429 → doğrudan upload yolu, uzun bekleme, yayın saatine kadar dene).
- FOTOĞRAFSIZ YAYIN YOK (Buğra, 16 Ara — kesin): bu seride fotoğrafsız yayın hiçbir koşulda yapılmaz. Saat geldiğinde foto yoksa: (1) konuyu, fotoğrafı bulunan başka bir kuyruk konusuyla değiştir; (2) o da yoksa yayını erteleyip denemeye devam et ve Buğra'ya bildir. Bir sonraki günün konusunun fotoğrafı bir gün önceden indirilip brand/foto/ altına konur.
- BUĞRA'NIN KONULARI (16 Ara): Buğra'nın verdiği konular kuyrukta `"bugra_istegi": true` ile işaretlenir ve öncelik sırasının en başına geçer ("planlanan" tarihi varsa o gün kullanılır). Fotoğrafı bir gün önceden indirilir.
- RAKAM KONTRASTI (Buğra, 17 Ara): dev rakamın lacivert blok üstündeki kısmı açık dokulu (parke/çim, turuncu-yeşil), beyaz zemine düşen alt kısmı lacivert olur; rakam hiçbir yerde zeminiyle aynı tonda kaybolmaz (tasarim.py: doku üstte, `num_bolum` % ile alt lacivert; varsayılan 80). Her Dev Ekran'da rakamın iki zeminde de okunduğunu gözle kontrol et.
- LOGOLAR (Buğra, 17 Ara): künyeli Dev Ekran'da takım logoları 84 px, künye kartlarının 3. sütunuyla aynı hizada (yeşil çizgi kart çizgisiyle hizalı).

- HAZIR ONAYLI POST (Buğra, 1 Oca 2027: "önceden hazırlayabiliriz… hazırla, planla, dursun. Zamanı geldiğinde sadece atarız"): çalışma anında posts/<bugün>/dev-ekran/ONAYLI.txt varsa yeni konu hazırlanmaz; klasördeki 01-ekran.jpg + 02-son.jpg ve caption.txt olduğu gibi create_carousel_post ile yayınlanır, log'a spec'teki "no" ile yazılır. Stok planı: docs/hazir-stok.md.
