# Günün Özeti (akşam Reel)
Hatırlatma metni: `[Forkas Arena · Akşam] gorevler/_ortak.md ve gorevler/gunun-ozeti.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 22:17.

8 Aralık 2026 kararı: Günün Özeti için **internet taraması ve 10'lu seçim listesi YOK** (_ortak 2 ve 3 bu görevde uygulanmaz). Özet, o gün Forkas Arena'da yayınlanan hikâyelerden kurulan bir **Reel**'dir.

- log/paylasilanlar.json'dan (hem `paylasimlar` hem `paylasilanlar` listesi) bugünün tarihli, `tur` = story ve `dosya` alanı JPEG olan kayıtları saat sırasıyla al. Aynı görsel iki kez varsa bir kez kullan. Dosyası olmayanı atla.
- Hikâye yoksa içerik hazırlama, mesaj atma (_ortak 11).
- `posts/YYYY-MM-DD/gunun-ozeti/reel.json` yaz ve `python3 pipeline/reel.py posts/YYYY-MM-DD/gunun-ozeti/reel.json posts/YYYY-MM-DD/gunun-ozeti` çalıştır.
  reel.json: `{"seri":"Günün Özeti","tarih":"8 Aralık 2026","alt":"Bugün Forkas Arena'da","aciklama":"hikâyede günün spor gündemi.","basliklar":[en fazla 4 kısa başlık, log konularından],"slaytlar":[hikâye yolları],"kapanis":"Yarın 10.00'da Günün Menüsü"}`
- Açılış/kapanış kartlarında UYARI varsa başlık sayısını ya da metni ayarla. Commit + push.
- Önizleme: reel.mp4 ve kapak.jpg SendUserFile ile; açıklama metni (1-2 cümle + soru, hashtag yok). Kaynak listesi gerekmez (hikâyeler zaten teyitli yayınlandı). Sonuna "Revize varsa yaz, yayın için YAYINLA yaz."
- YAYINLA gelince `create_video_post` (video_url = raw .../gunun-ozeti/reel.mp4, cover_url = raw .../gunun-ozeti/kapak.jpg, share_to_feed true, caption). Log'a tur "reels" olarak ekle.
