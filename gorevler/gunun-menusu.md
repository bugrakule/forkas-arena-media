# Günün Menüsü (sabah 10:00 – kaydırmalı post + 1 hikâye)
Hatırlatma metni: `[Forkas Arena · Sabah] gorevler/_ortak.md ve gorevler/gunun-menusu.md talimatlarını uygula.`
Sonraki çalıştırma: yarın — iş günü ise 09:47, hafta sonu ya da resmi tatil ise 11:47 (aşağıdaki saat kuralı).

9 Aralık 2026 (10:24) kararı: Günün Menüsü KAYDIRMALI post + 1 duyuru hikâyesi. (Dünün Özeti ayrı görevdir: gorevler/dunun-ozeti.md, 09:00.) Reel ve sabah hikâyesi yok.

- Seçim (_ortak 2): bugünün olaylarını _otomatik.md › 3 önceliğiyle kendin seç (3–6 maç/olay; saat TSİ, kanal). Büyük 4 ya da milli maç varsa _otomatik › 5'teki "Maç sonu" kontrolünü planla. Gün/saat/kanal iki kaynakla teyitli. Pazartesi haftanın büyük olaylarını da ekle.
- Slaytlar (posts/YYYY-MM-DD/gunun-menusu/, örnek posts/2026-12-09/gunun-menusu/spec.json): 1) kapak `cover` (highlights: saat + maç, en çok 4); 2) günün en büyük maçı `spotlight` (comp, home, away, info [Saat, Kanal, Hakem], points); 3+) spor başına bir `compact` sayfa (Futbol, Voleybol, Basketbol, diğer), sayfa başına en çok 6-7 satır.
- Hikâye: posts/YYYY-MM-DD/duyuru-hikaye/ içinde `story` "Günün Menüsü yayında" (kicker "Günün Menüsü · tarih", text tek cümle, points = 4 öne çıkan maç "saat maç"). Örnek: posts/2026-12-09/duyuru-hikaye/spec.json.
- Önizleme: slaytlar + hikâye + açıklama (PRENSIPLER 11: giriş + emojili sayfa maddeleri + soru, hashtag yok) + Kaynaklar. Otomatik modda önizleme yerine doğrudan yayın + rapor: önce create_carousel_post (image_urls, caption), sonra create_story (duyuru). Log'a ekle.

## Saat kuralı (10 Aralık 2026, kullanıcı kararı)
- Hafta içi iş günleri: 09:47 çalışır, ~10:00'da hazır.
- Cumartesi, Pazar ve resmi tatil günleri (config/ozel-gunler.json'da "tatil": true): 11:47 çalışır, ~12:00'de hazır.
- Bir sonraki çalışmayı kurarken YARININ türüne bak: iş günü → 09:47, hafta sonu/tatil → 11:47 (Europe/Istanbul).
