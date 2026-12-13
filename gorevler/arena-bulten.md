# ARENA BÜLTEN — mavi sütun (her gün 10:00, kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Arena Bülten] gorevler/_ortak.md ve gorevler/arena-bulten.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 10:00 (her gün aynı saat; ızgara sırası mavi → beyaz → yeşil).

Dünün Özeti + Günün Menüsü tek gönderide (Buğra, 12 Ara). Tasarım: retro maç programı, MAVİ kâğıt — `python3 pipeline/izgara.py spec.json out/` (`"kose":"bulten"`, slaytlar render.py türleri). Örnek: posts/onizleme-izgara/bulten.json.
- Tara: DÜNÜN önemli sonuçları (önce Türk takımları tüm branşlarda, Süper Lig, Avrupa kupaları, milli takımlar; sonra Avrupa'nın büyük maçları, NBA/EuroLeague, voleybol, tenis, F1, dövüş, satranç) ve BUGÜNÜN maçları (saat TSİ + kanal). Her bilgi iki kaynak. Amedspor kuralı (_otomatik 3b).
- YAPI (Buğra, 13 Ara 10:45 — iki kaydırmalının birleşimi gibi; örnek: posts/onizleme-bulten-v2/spec.json):
  1. ANA KAPAK — `{"type":"bkapak","tarih":"13 Aralık 2026 · Pazar","bolumler":[{"baslik":"Dünün Özeti","ozet":["3 kısa madde"],"sayfa":"Sayfa 2–5"},{"baslik":"Günün Menüsü","ozet":["büyük maç + saat","… maç daha"],"sayfa":"Sayfa 6–7"}]}`. Tek satır "Arena Bülten"; altında solda AÇIK tonlu Dünün Özeti, sağda KOYU tonlu Günün Menüsü paneli. 01/02 numarası yok, tek maç skoru yok. Arka planda taktik tahtası çizimi durur; paneller altta, retro etiket başlıklı, yeşil gölgeli; maddelerde takım logoları (ozet maddesi {"t":metin,"logo":[takımlar]}).
  2. BÖLÜM AYIRACI 01 — `{"type":"bolum","ton":"a","baslik":"Dünün Özeti","icerik":[bu bölümdeki sayfaların başlıkları]}` (açık ton).
  3. Dünün haberleri: Manşet (`story`+`"format":"post"`, title "Manşet", dünün en çarpıcı skoru + goller + tek cümle `text`), sonra `goals` (sayfa başına en çok 4 maç; Türk takımları önce), branş sayfaları (`compact`).
  4. BÖLÜM AYIRACI 02 — `{"type":"bolum","ton":"b","baslik":"Günün Menüsü","icerik":[...]}` (koyu ton).
  5. Bugünün maçları: büyük maç `spotlight` (Saat, Kanal) + diğerleri `points` / `compact` (saat · maç · kanal).
  Her sayfada "Kaydır →" + "02 / 07" sayfa numarası otomatik basılır (izgara.py sayfa_no). Toplam 5–9 sayfa (Instagram sınırı 10).
- Maç yoksa da çıkar: "Bugün maç yok" + haftanın takvimi (`compact`). Izgara boş kalmaz.
- Açıklama: PRENSIPLER 11 (giriş + sayfa başına emojili madde + 💬 soru).
- "… yayında" duyuru hikâyesi ATILMAZ (Buğra, 13 Ara).
- Büyük 4 ya da milli takım maçı varsa _otomatik › 5 "Maç sonu" kontrolünü planla.
- Yayın: yalnızca create_carousel_post. Log: seri "Arena Bülten", tur "post".
