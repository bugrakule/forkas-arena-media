# Forkas Arena – çekirdek prensipler (bağlayıcı)

**ANA KURAL (Buğra, 13 Ara 2026):** Genel tasarım kuralları = docs/marka-sistemi.md (kreatif yönlendirme). Renkler #173B82 · #22C66B · #FFFFFF · #F4EBD6 · #101B2B.
- Her içerik için BAĞIMSIZ art direction: önceki tasarımı/şablonu otomatik kopyalama; tasarımlar arasında görsel çeşitlilik, marka bütünlüğü korunur.
- İlk taslakta bile sıradan Canva şablonu, yapay zekâ posteri, gereksiz dekoratif efekt yok. Hedef: profesyonel spor medya markasının yayınlayacağı seviye.
- Fotoğraf: yalnız serbest lisanslı arşiv (Wikimedia Commons vb.); kaynak satırında fotoğrafçı + lisans (ör. "Fotoğraf: X / Wikimedia Commons, CC BY-SA 4.0"). Haber sitesi/ajans fotoğrafı yok, sahte/üretilmiş fotoğraf yok.
- Köşe sistemi (izgara) ve otomasyon tasarımlar Buğra'nın onayıyla yeniden açılana kadar DURAKLATILDI.


## İçerik
1. Kart 3 saniyede ve bağlamsız anlaşılır; kartta tek mesaj.
2. Her öğe: ne, kim, ne zaman (gün adı + tarih + saat TSİ), nerede, neden önemli; maçta yayın kanalı.
3. Çıplak sayı yok (birim/etiket), kısaltma yok (Şampiyonlar Ligi), takvimde yarım liste yok; sığmazsa kartı böl.
4. Uydurma yok; önemli bilgi iki kaynakla teyitli.
5. Ton tarafsız, kısa cümle, abartı ölçülü. Başlık ~25 karakter, tek satır hedef (en çok 2).
10. Haber dili: gelecek olay "-acak/-ecek"; geniş zaman ve konuşma dili yok.
11. Açıklama (post + Reels): 1–2 cümle giriş → her sayfa için emojili madde + tek satır özet → 💬 tek soru. Hashtag yok, kaynak linki yok. Hikâyede açıklama yok.

## Tasarım
GÜNCEL SON HÂL (Buğra, 13 Ara 01:10): docs/onayli-tasarimlar/ — Bülten mavi retro, Dev Ekran İsviçre stili, Perde Arkası Art Deco (+ Canva Perde Arkası), hikâyeler retro. Üreticiler: pipeline/izgara.py, pipeline/render.py. docs/marka-sistemi.md genel yönlendirme olarak kalır; onaylı görsellerle çelişirse onaylı görseller geçerlidir.

## Yayın
- Revize görsel yeni yoldan (v2) yayınlanır (CDN önbelleği). Windsor silemez; hatalıyı Buğra siler.
- Izgara/yayın planı: docs/izgara-plani.md (içerik ve saatler; renk/akım kararları geçersiz).

## Yayın öncesi kontrol
İçerik: bağlamsız anlaşılıyor mu · çıplak sayı/gün adsız tarih yok mu · 5 soru + kanal var mı · bilgiler iki kaynakla doğru mu. Tasarım: docs/marka-sistemi.md › 9 (Step 4 Quality Control) soruları.
