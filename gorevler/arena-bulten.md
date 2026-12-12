# ARENA BÜLTEN — mavi sütun (her gün 10:00, kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Arena Bülten] gorevler/_ortak.md ve gorevler/arena-bulten.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 10:00 (her gün aynı saat; ızgara sırası mavi → beyaz → yeşil).

Dünün Özeti + Günün Menüsü tek gönderide (Buğra, 12 Ara). Tasarım: NEOKLASİK (Buğra, 12 Ara 23:18) — lacivert zemin, krem alınlık, İon sütunları, meander bordürü, defne çelengi, Roma rakamlı tarih, klasik serif büyük harf. `python3 pipeline/izgara.py spec.json out/` (`"kose":"bulten"`, sayfa türleri cover/results/program). Örnek: posts/onizleme-izgara/bulten.json.
- Tara: DÜNÜN önemli sonuçları (önce Türk takımları tüm branşlarda, Süper Lig, Avrupa kupaları, milli takımlar; sonra Avrupa'nın büyük maçları, NBA/EuroLeague, voleybol, tenis, F1, dövüş, satranç) ve BUGÜNÜN maçları (saat TSİ + kanal). Her bilgi iki kaynak. Amedspor kuralı (_otomatik 3b).
- Sayfalar (posts/YYYY-MM-DD/arena-bulten/, 3–7 sayfa):
  1. Kapak `cover` — roma_tarih (bugün, ör. XIII · XII · MMXXVI), dünün EN ÇARPICI skoru (home/away/score + goller), comp ("DÜN GECE · <organizasyon>"), today ("19.00 · Fenerbahçe – Trabzonspor").
  2. "Dün gece" `results` — groups [{comp, rows [[ev, skor, dep]]}]; sayfa başına en çok 6 satır, fazlası yeni sayfa; Türk takımları önce; branş başına grup (voleybol set skoru "3-1").
  3. "Bugün" `program` — rows [[saat, ev, dep, kanal]], sayfa başına en çok 3 maç; sub = organizasyon/hafta.
- Maç yoksa da çıkar: "Bugün maç yok" + haftanın takvimi (`program`, saat yerine gün). Izgara boş kalmaz.
- Açıklama: PRENSIPLER 11 (giriş + sayfa başına emojili madde + 💬 soru).
- Hikâye: "Arena Bülten yayında" duyurusu (story; points = 3–4 öne çıkan sonuç/maç).
- Büyük 4 ya da milli takım maçı varsa _otomatik › 5 "Maç sonu" kontrolünü planla.
- Yayın: create_carousel_post → create_story. Log: seri "Arena Bülten", tur "post".
