# Forkas Arena — oturum devri (13 Ara 2026 21:00)
Neden: fotoğraf alan adları (Unsplash, Pexels, Pixabay, Wikimedia, Flickr, football-logos.cc) yalnız "Default" bulut ortamında açık. Eski oturum o ortamda değildi.
Yeni oturum (Default ortamı) otomasyonu devralır.

## Yeni oturumun yapacakları
1. Repo: bugrakule/forkas-arena-media (push gerekli) → klonla. Önce oku: PRENSIPLER.md, gorevler/_ortak.md, gorevler/_otomatik.md, docs/v4-sanat-yonetimi.md, docs/kapak-sistemi.md, brand/foto/README.md, brand/logos/KAYNAKLAR.md. Son 15 log: `jq -c '.paylasimlar[-15:]' log/paylasilanlar.json`.
2. Instagram: Windsor bağlayıcısı, hesap forkasarena 17841473778064797 (forkasapp 17841462772682832 yalnız istenirse).
3. Zamanlanmış görevler — TEKRARLAYAN olarak kur (her çalışma yeni oturum, Default ortam), Europe/Istanbul:
   - Bülten her gün 19:00 (15 Ara itibarıyla) → "[Forkas Arena · Bülten] gorevler/_ortak.md ve gorevler/arena-bulten.md talimatlarını uygula."
   - Dev Ekran her gün 14:00 (15 Ara itibarıyla) → "[Forkas Arena · Dev Ekran] gorevler/_ortak.md ve gorevler/dev-ekran.md talimatlarını uygula."
   - Perde Arkası her gün 10:00 (15 Ara itibarıyla) → "[Forkas Arena · Perde Arkası] gorevler/_ortak.md ve gorevler/perde-arkasi.md talimatlarını uygula."
   - Gündem taraması 07:07, 09:07, 11:07, 13:07, 15:07, 17:07, 19:07, 21:07, 23:07, 01:07 → "[Forkas Arena · Gündem] gorevler/_ortak.md ve gorevler/gundem.md talimatlarını uygula."
   - Maç sonu kontrolleri (büyük 4 / milli takım) ve 31 Ara yılbaşı hazırlığı: görev dosyalarına göre tek seferlik.
   Her çalışma başında repo klonlanır/çekilir; tekrarlayan kurulumda "sonraki çalışmayı planla" adımı ATLANIR.
4. Rapor: her çalışmadan sonra kısa liste + bildirim (gorevler/_ortak.md). Dil: Türkçe.
5. Fotoğraf: brand/foto/README.md — telifsiz havuzlardan indir, atıfla, `"foto"` alanıyla kullan. Ajans/haber fotoğrafı ve izinsiz gerçek kişi fotoğrafı yok.

## Eski oturum
Yeni oturum kurulumu doğrulayınca eski oturumun bekleyen tek seferlik görevleri silinir (çift paylaşım olmasın).
