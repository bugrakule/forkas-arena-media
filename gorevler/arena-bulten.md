# ARENA BÜLTEN — mavi sütun (her gün 10:00, kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Arena Bülten] gorevler/_ortak.md ve gorevler/arena-bulten.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 10:00 (her gün aynı saat; ızgara sırası mavi → beyaz → yeşil).

Dünün Özeti + Günün Menüsü tek gönderide (Buğra, 12 Ara). Tasarım: retro maç programı, MAVİ kâğıt — `python3 pipeline/izgara.py spec.json out/` (`"kose":"bulten"`, slaytlar render.py türleri). Örnek: posts/onizleme-izgara/bulten.json.
- Tara: DÜNÜN önemli sonuçları (önce Türk takımları tüm branşlarda, Süper Lig, Avrupa kupaları, milli takımlar; sonra Avrupa'nın büyük maçları, NBA/EuroLeague, voleybol, tenis, F1, dövüş, satranç) ve BUGÜNÜN maçları (saat TSİ + kanal). Her bilgi iki kaynak. Amedspor kuralı (_otomatik 3b).
- Sayfalar (posts/YYYY-MM-DD/arena-bulten/, 3–7 sayfa):
  1. Kapak — `story` + `"format":"post"`, title "Arena Bülten", tag "Arena Bülten" + `"tag_sabit":true`, kicker "<bugünün tarihi> · <gün>", comp "Dün gece · <organizasyon>", dünün EN ÇARPICI skoru (home/away/score, goller), text = bugünün en büyük maçı tek cümle ("Bu akşam 19.00'da Kadıköy'de derbi var.").
  2. "Dün gece" — `goals` (maç başına goller; sayfa başına en çok 4 maç, fazlası yeni sayfa; Türk takımları önce, `tr:true`). Branş başına ayrı sayfa olabilir (voleybol/basketbol skorları `compact`).
  3. "Bugün" — günün en büyük maçı `spotlight` (Saat, Kanal, Stat, Hakem) + diğer maçlar `points` ya da ayrı `compact` sayfa (saat · maç · kanal).
- Maç yoksa da çıkar: "Bugün maç yok" + haftanın takvimi (`compact`). Izgara boş kalmaz.
- Açıklama: PRENSIPLER 11 (giriş + sayfa başına emojili madde + 💬 soru).
- Hikâye: "Arena Bülten yayında" duyurusu (story; points = 3–4 öne çıkan sonuç/maç).
- Büyük 4 ya da milli takım maçı varsa _otomatik › 5 "Maç sonu" kontrolünü planla.
- Yayın: create_carousel_post → create_story. Log: seri "Arena Bülten", tur "post".
