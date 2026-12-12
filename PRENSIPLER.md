# Forkas Arena – çekirdek prensipler (bağlayıcı)

**ANA KURAL (Buğra, 13 Ara 2026):** Genel tasarım kuralları = docs/marka-sistemi.md (kreatif yönlendirme). Renkler #173B82 · #22C66B · #FFFFFF · #F4EBD6 · #101B2B.
- Her içerik için BAĞIMSIZ art direction: önceki tasarımı/şablonu otomatik kopyalama; tasarımlar arasında görsel çeşitlilik, marka bütünlüğü korunur.
- İlk taslakta bile sıradan Canva şablonu, yapay zekâ posteri, gereksiz dekoratif efekt yok. Hedef: profesyonel spor medya markasının yayınlayacağı seviye.
- Fotoğraf: yalnız serbest lisanslı arşiv (Wikimedia Commons vb.); kaynak satırında fotoğrafçı + lisans (ör. "Fotoğraf: X / Wikimedia Commons, CC BY-SA 4.0"). Haber sitesi/ajans fotoğrafı yok, sahte/üretilmiş fotoğraf yok.
- Aşağıdaki eski tasarım maddeleri marka-sistemi.md ile çelişirse marka-sistemi.md geçerlidir. Köşe sistemi (izgara) ve otomasyon tasarımlar Buğra'nın onayıyla yeniden açılana kadar DURAKLATILDI.

Ölçüler, şablon ve slayt türü ayrıntıları: docs/tasarim-ayrinti.md — yalnız yeni şablon/tasarım sorunu olduğunda oku.

## İçerik
1. Kart 3 saniyede ve bağlamsız anlaşılır; kartta tek mesaj.
2. Her öğe: ne, kim, ne zaman (gün adı + tarih + saat TSİ), nerede, neden önemli; maçta yayın kanalı.
3. Çıplak sayı yok (birim/etiket), kısaltma yok (Şampiyonlar Ligi), takvimde yarım liste yok; sığmazsa kartı böl.
4. Uydurma yok; önemli bilgi iki kaynakla teyitli.
5. Ton tarafsız, kısa cümle, abartı ölçülü. Başlık ~25 karakter, tek satır hedef (en çok 2).
10. Haber dili: gelecek olay "-acak/-ecek"; geniş zaman ve konuşma dili yok.
11. Açıklama (post + Reels): 1–2 cümle giriş → her sayfa için emojili madde + tek satır özet → 💬 tek soru. Hashtag yok, kaynak linki yok. Hikâyede açıklama yok.

## Tasarım (render.py uygular; UYARI kalmayana kadar düzelt)
- Retro maç programı: krem kâğıt, mavi-yeşil marka çekirdeği, Anton başlık. Yalnız render.py; haber/kişi fotoğrafı ve yapay zekâ görseli yok.
- Her slayta `comp`: lig teması + resmi logo + soluk kupa silueti. Sağ üst etiket = organizasyon adı ("Gece" gibi genel etiket yok); çok organizasyonlu sayfada seri adı.
- Logo her yerde (kulüp, bayrak, organizasyon; toplu skor satırları dahil). Logolar çizilmez; eksikse brand/logos/KAYNAKLAR.md ile bulup ekle, bulunamazsa raporda belirt.
- Ferahlık: hikâyede ≥140 px, postta ≥90 px nefes payı. Sıkışıklıkta aralık daraltılmaz, metin/öğe kesilir. Büyük sayı birimiyle birlikte; boş satır yok.
- Hiyerarşi: sayfada tek Anton başlık. Skorbord kutusuz, kaybeden soluk değil. Ek bilgi = lacivert not kartı (yeşil şerit); cümlesi kurallı, tek, ≤~10 kelime, noktayla biter. Etiket önünde kutucuk yok; zeminde beyaz kutu yok.
- Hikâye güvenli alanı: üst/alt 250 px. Yazı post ≥32/24 px, hikâye +4 px.
- Her paylaşım konuya özel dokunuş taşır (skorda goller + dakika, Türk skoru vurgulu). Kurallar post, carousel, hikâye ve Reels'in tümüne geçerli.

## Yayın
- Revize görsel yeni yoldan (v2) yayınlanır (CDN önbelleği). Windsor silemez; hatalıyı Buğra siler.
- Izgara: günde tam 3 post — Arena Bülten (mavi, neoklasik), Dev Ekran (beyaz, İsviçre stili), Perde Arkası (yeşil, Art Deco); gerisi hikâye. Ayrıntı: gorevler/_otomatik.md › 0 ve 4, docs/izgara-plani.md.

## Yayın öncesi kontrol
Bağlamsız anlaşılıyor mu · çıplak sayı/gün adsız tarih/kısaltma yok mu · 5 soru + kanal var mı · taşan/kesilen/küçük yazı yok mu · sayfa dengeli mi · kaynak satırı ve ilerleme noktaları var mı.
