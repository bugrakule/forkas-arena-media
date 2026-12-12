# Dünün Özeti (sabah 09:00 – kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Dünün Özeti] gorevler/_ortak.md ve gorevler/dunun-ozeti.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 08:47.

9 Aralık 2026 kararı: Dünün Özeti yalnızca bizim paylaştıklarımızdan değil, DÜN OLAN tüm önemli sonuçlardan yapılır. 10'lu seçim listesi yok; Buğra içerikleri hazır taslak üzerinden onaylar.

- Tara: dünün tüm önemli skorları; önce Türk takımları (futbol, basketbol, voleybol, Avrupa ve dünya organizasyonları, Süper Lig), sonra Avrupa futbolunun büyük maçları, EuroLeague/NBA (Türk oyuncular), satranç, tenis, F1, UFC, e-spor. Her skor iki kaynakla, tarihin dün olduğundan emin ol. Dünün gündem haberlerinden en önemli 3-4'ü de girer.
- Slaytlar (posts/YYYY-MM-DD/dunun-ozeti/, en fazla 8; örnek: posts/2026-12-09/dunun-ozeti/spec.json):
  1. Kapak `cover`: title "Dünün Özeti", kicker dünün tarihi, highlights en çok 4 [skor, maç].
  2. "Temsilcilerimiz" `compact`: Türk takımlarının skorları spora göre gruplu ([skor, maç, organizasyon]).
  3. Avrupa / dünya sonuçları `compact` (en çok 6-7 satır).
  4-5. Günün en büyük 1-2 maçı/olayı için detay kartı (`type: story`, `format: post`, number = skor, info = goller/kartlar).
  6. "Gündemden" `list` (rows [etiket, başlık, rakam]).
- Hikâye: posts/YYYY-MM-DD/duyuru-hikaye/ içinde `story` "Dünün Özeti yayında" (kicker "Dünün Özeti · dünün tarihi", text tek cümle, points = 4 öne çıkan sonuç). Örnek: posts/2026-12-09/duyuru-hikaye/spec.json.
- Önizleme: görseller + hikâye + açıklama (PRENSIPLER 11: giriş + emojili sayfa maddeleri + soru, hashtag yok) + Kaynaklar. Otomatik modda doğrudan yayın + rapor (_otomatik.md). Format (12 Ara Buğra kararı): Dünün Özeti HER GÜN post olarak çıkar; Türk temsilcileri + dünyadaki büyük sonuçlar aynı carousel'de. Önceden hikâye olarak atılmış olması postu atlamak için sebep değildir. Ek hikâye en fazla 2.
- Yayın: önce create_carousel_post (image_urls sırayla, caption), sonra create_story (duyuru). Log'a tur "post", seri "Dünün Özeti".
