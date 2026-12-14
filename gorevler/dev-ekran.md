# DEV EKRAN — beyaz sütun (her gün 19:00, tek görsel post)
Hatırlatma metni: `[Forkas Arena · Dev Ekran] gorevler/_ortak.md ve gorevler/dev-ekran.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 19:00.

Tek dev rakam + altında tek cümle. TASARIM v4 (Buğra onayı 13 Ara 16:55 — "luxury editorial sports magazine", beyaz kâğıt): `python3 pipeline/v4/tasarim.py --spec spec.json out/` ile `{"pages":[{"type":"ekran",...}]}`. Alanlar: no, date, tag, comps[], number (≤4 karakter), unit ["SATIR1","SATIR2"], range (mono, <br> olabilir), line, meta (<br>), crests[], timeline {label, goals[[dk,isim]], hot[a,b], hot_label} (yalnız dakikalı istatistikte; yoksa çıkar), source. Örnek: posts/onizleme-v4/04-dev-ekran.jpg.
- MASTER KAPAK (Buğra, 13 Ara 17:02): carousel'in 1. sayfası `{"type":"master","kose":"ekran", …}` — alanlar docs/kapak-sistemi.md §2. Sahne/doku/motif içeriğin sporuna göre seçilir.
- Rakam seçimi: son 24 saatin ya da günün gündemine bağlı, şaşırtıcı ve paylaşılmaya değer TEK istatistik (seri, rekor, dakika, yüzde, puan farkı, kariyer sayısı). Tüm sporlar; Türkiye önce. İki kaynakla teyitli; hesaplanan rakamda hesabı kaynaklardaki verilerle yap.
- (Eski alan açıklaması) number (en çok 4 karakter: "17", "%75", "38"), unit (2–3 kelime, iki satıra bölünür: "DAKİKADA 3 GOL"), line (kurallı tek cümle, ≤ ~12 kelime), meta (organizasyon · hafta <br> maç/olay), no (köşenin sıra numarası: log'daki son Dev Ekran no + 1, 3 hane).
- Açıklama: kısa — 1–2 cümle bağlam + 💬 soru; emoji 1–2; hashtag/kaynak linki yok.
- Yayın: create_image_post (image_url, caption). Log: seri "Dev Ekran", tur "post", no.
