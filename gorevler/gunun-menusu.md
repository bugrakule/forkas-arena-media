# Günün Menüsü (sabah Reel)
Hatırlatma metni: `[Forkas Arena · Sabah] gorevler/_ortak.md ve gorevler/gunun-menusu.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 09:47.

8 Aralık 2026 kararı: eski "Sporda Bugün" / "Bu Hafta" postu kalktı. Her sabah bu görev **Günün Menüsü** adıyla bir **Reel** üretir.

- Kapsam: bugünün önemli spor olayları; Süper Lig, Türk takımlarının Avrupa maçları (futbol, basketbol, voleybol), EuroLeague, büyük dünya olayları (F1, tenis, UFC, NBA, satranç, e-spor). Pazartesi ek olarak haftanın büyük olaylarını da listele (Reel'in adı yine Günün Menüsü). Dünkü Günün Özeti notlarını dikkate al.
- Seçim (_ortak 2): bugünün en önemli 10 olayını tüm sporlardan listele (saat TSİ, kanal kısa notuyla); Buğra'nın seçtiklerinden üret. Gün, saat, kanal iki kaynakla teyit edilir.
- Slaytlar: her seçilen olay için bir hikâye kartı (render.py `story` türü; maçta home/away + comp + info [Saat, Kanal, Stat]; aynı spordan birkaç kısa maç varsa tek kartta `items`). Klasör: `posts/YYYY-MM-DD/gunun-menusu/`, spec.json + JPEG'ler. UYARI kalmayana kadar düzelt.
- Reel: aynı klasöre `reel.json` yaz ve `python3 pipeline/reel.py posts/YYYY-MM-DD/gunun-menusu/reel.json posts/YYYY-MM-DD/gunun-menusu/reel` çalıştır.
  reel.json: `{"seri":"Günün Menüsü","tarih":"9 Aralık 2026","alt":"Bugün sahada","aciklama":"maç ve olay seni bekliyor.","sayi":<olay sayısı>,"basliklar":[en fazla 4 kısa başlık],"slaytlar":[kart yolları, saat sırasıyla],"kapanis":"Akşam Günün Özeti'nde buluşalım"}`
- Hikâyeler (günlük standart 2 hikâye): (1) Reel'in açılış kartı `reel/00-acilis.jpg` duyuru olarak, (2) günün en büyük maçının kartı.
- Önizleme: reel.mp4 + kapak + 2 hikâye SendUserFile ile; açıklama metni (_ortak 6) ve Kaynaklar. YAYINLA gelince: Reel `create_video_post` (video_url = raw .../reel/reel.mp4, cover_url = raw .../reel/kapak.jpg, share_to_feed true, caption), ardından 2 hikâye `create_story`.
- Önemli olay yoksa içerik hazırlama (_ortak 11).
