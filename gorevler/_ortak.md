# Ortak kurallar (tüm Forkas Arena görevleri)

Türkçe konuş. Görevler Buğra ile olan tek sohbette send_later hatırlatmalarıyla çalışır. Seçim, format ve yayın: gorevler/_otomatik.md (otomatik mod). Onaylı mod yalnız Buğra isterse: docs/onayli-mod.md.

**Token düsturu:** Yalnızca görevin gerektirdiği dosya/bölümü oku; tüm repoyu tarama. Uzun çıktıları filtrele (grep/jq/tail). Log'dan yalnız son kayıtları oku. İş bitince /compact öner.

0. **Önce bir sonraki çalıştırmayı kur.** Görev dosyasındaki "Sonraki çalıştırma" kuralına göre `send_later` (`at`: `YYYY-MM-DDTHH:MM:00[Europe/Istanbul]`, initiation human_schedule). Mesaj: görev dosyasının üstündeki "Hatırlatma metni". Atlanırsa zincir kopar.
1. Repo: `/home/claude/forkas-arena-media`; yoksa `add_repo` (bugrakule/forkas-arena-media, push) + klon, varsa `git pull -q --ff-only`.
   Her görevde oku: bu dosya, _otomatik.md, görev dosyası, PRENSIPLER.md. Yalnız gerektiğinde: RUNBOOK.md, config/seriler.json, docs/tasarim-ayrinti.md, brand/logos/KAYNAKLAR.md.
   Log'u tamamen okuma: `jq -c '.paylasimlar[-15:]' log/paylasilanlar.json` (ya da tarihle grep).
2. Teyit: her bilgi açılan bir kaynak sayfasında açıkça geçer; önemli bilgi iki kaynakla. Uydurma yok. Maçta gün, saat (TSİ), kanal; kanal bulunamazsa yazma.
3. Metin: haber dili ve açıklama yapısı PRENSIPLER 10–11.
4. Görsel (v4, 13 Ara 16:55): postlar `pipeline/v4/tasarim.py --spec spec.json out/`, hikâyeler `pipeline/v4/hikaye.py spec.json out/`. UYARI (taşma / 2 satır) kalmayana kadar düzelt; çıktı JPG'lerine bakıp PRENSIPLER kontrolünü uygula. Eski render.py/izgara.py kullanılmaz. Etikete organizasyonu, comps[]'e logosunu yaz. Eksik logoyu KAYNAKLAR.md prosedürüyle ekle (önce GitHub açık repoları); eklenemeyeni raporda bildir.
5. Yayın: Windsor.ai (ToolSearch ile yükle), connector instagram, hesap 17841473778064797; post create_carousel_post (image_urls, caption), hikâye create_story (image_url), Reel create_video_post (video_url, cover_url, share_to_feed true, caption). Görsel linki https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol> (JPEG); aynı yolda dosya yeniden üretildiyse önbellek eskisini verir: commit SHA ile link kullan (main yerine `git rev-parse HEAD`). is_ai_generated gönderme.
6. log/paylasilanlar.json › paylasimlar'a ekle (tarih, saat, seri, tur, konu, dosya, media_id), commit + push.
7. Yapacak iş yoksa tek satır not + bildirim (_otomatik › 1.6); 0. adım yine yapılmış olmalı.
- DİL (Buğra, 17 Ara — kesin): Buğra'ya verilen her cevap, rapor ve bildirim TÜRKÇE yazılır; İngilizce cevap verilmez.
