# Ortak kurallar (tüm Forkas Arena görevleri)

**DURAKLATILDI (Buğra, 12 Ara 23:28): tasarımlar yeniden çalışılana kadar HİÇBİR yayın yapılmaz. Bir görev tetiklenirse hiçbir şey paylaşma, sonraki çalıştırmayı kurma; Buğra'ya "görevler duraklatıldı" de ve bitir.**

Türkçe konuş. Görevler Buğra ile olan tek sohbette send_later hatırlatmalarıyla çalışır. Seçim, format ve yayın: gorevler/_otomatik.md (otomatik mod). Onaylı mod yalnız Buğra isterse: docs/onayli-mod.md.

**Token düsturu:** Yalnızca görevin gerektirdiği dosya/bölümü oku; tüm repoyu tarama. Uzun çıktıları filtrele (grep/jq/tail). Log'dan yalnız son kayıtları oku. İş bitince /compact öner.

0. **Önce bir sonraki çalıştırmayı kur.** Görev dosyasındaki "Sonraki çalıştırma" kuralına göre `send_later` (`at`: `YYYY-MM-DDTHH:MM:00[Europe/Istanbul]`, initiation human_schedule). Mesaj: görev dosyasının üstündeki "Hatırlatma metni". Atlanırsa zincir kopar.
1. Repo: `/home/claude/forkas-arena-media`; yoksa `add_repo` (bugrakule/forkas-arena-media, push) + klon, varsa `git pull -q --ff-only`.
   Her görevde oku: bu dosya, _otomatik.md, görev dosyası, PRENSIPLER.md. Yalnız gerektiğinde: RUNBOOK.md, config/seriler.json, docs/tasarim-ayrinti.md, brand/logos/KAYNAKLAR.md.
   Log'u tamamen okuma: `jq -c '.paylasimlar[-15:]' log/paylasilanlar.json` (ya da tarihle grep).
2. Teyit: her bilgi açılan bir kaynak sayfasında açıkça geçer; önemli bilgi iki kaynakla. Uydurma yok. Maçta gün, saat (TSİ), kanal; kanal bulunamazsa yazma.
3. Metin: haber dili ve açıklama yapısı PRENSIPLER 10–11.
4. Görsel: Tasarım: YALNIZCA docs/marka-sistemi.md (Buğra, 13 Ara) — her post için bağımsız art direction; önceki tasarım/şablon kopyalanmaz. Üretilen görsele bakıp marka-sistemi.md › 9 kalite kontrolünü uygula. Slayta `sport` (futbol, basketbol, voleybol, tenis, f1, dovus, satranc, espor) ve `comp` (lig/organizasyon) yaz. Eksik logoyu KAYNAKLAR.md prosedürüyle ekle (önce GitHub açık repoları); eklenemeyeni raporda bildir. PNG'leri commit'leme.
5. Yayın: Windsor.ai (ToolSearch ile yükle), connector instagram, hesap 17841473778064797; post create_carousel_post (image_urls, caption), hikâye create_story (image_url), Reel create_video_post (video_url, cover_url, share_to_feed true, caption). Görsel linki https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol> (JPEG). is_ai_generated gönderme.
6. log/paylasilanlar.json › paylasimlar'a ekle (tarih, saat, seri, tur, konu, dosya, media_id), commit + push.
7. Yapacak iş yoksa tek satır not + bildirim (_otomatik › 1.6); 0. adım yine yapılmış olmalı.
