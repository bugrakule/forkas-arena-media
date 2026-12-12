# DEV EKRAN — beyaz sütun (her gün 13:00, tek görsel post)
Hatırlatma metni: `[Forkas Arena · Dev Ekran] gorevler/_ortak.md ve gorevler/dev-ekran.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 13:00.

Tek dev rakam + altında tek cümle. Tasarım: İsviçre / Uluslararası Tipografik Stil — `pipeline/izgara.py` (`"kose":"ekran"`). Örnek: posts/onizleme-izgara/ekran.json.
- Rakam seçimi: son 24 saatin ya da günün gündemine bağlı, şaşırtıcı ve paylaşılmaya değer TEK istatistik (seri, rekor, dakika, yüzde, puan farkı, kariyer sayısı). Tüm sporlar; Türkiye önce. İki kaynakla teyitli; hesaplanan rakamda hesabı kaynaklardaki verilerle yap.
- Alanlar: number (en çok 4 karakter: "17", "%75", "38"), unit (2–3 kelime, iki satıra bölünür: "DAKİKADA 3 GOL"), line (kurallı tek cümle, ≤ ~12 kelime), meta (organizasyon · hafta <br> maç/olay), no (köşenin sıra numarası: log'daki son Dev Ekran no + 1, 3 hane).
- Açıklama: kısa — 1–2 cümle bağlam + 💬 soru; emoji 1–2; hashtag/kaynak linki yok.
- Yayın: create_image_post (image_url, caption). Log: seri "Dev Ekran", tur "post", no.
