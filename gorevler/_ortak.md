# Ortak kurallar (tüm Forkas Arena görevleri)

Bu görevler Buğra ile olan TEK konuşmada çalışır (send_later hatırlatmalarıyla). Kullanıcıyla Türkçe konuş.

0. **Önce bir sonraki çalıştırmayı kur.** Görev dosyasındaki "Sonraki çalıştırma" kuralına göre `send_later` ile bir sonraki hatırlatmayı planla (Europe/Istanbul saatiyle, `at` alanında `YYYY-MM-DDTHH:MM:00[Europe/Istanbul]`). Mesaj metni: görev dosyasının en üstündeki "Hatırlatma metni". Bu adım atlanırsa zincir kopar.
1. Repo: `/home/claude/forkas-arena-media`. Yoksa `add_repo` (bugrakule/forkas-arena-media, push) ile ekleyip klonla; varsa `git pull --ff-only`. RUNBOOK.md, PRENSIPLER.md, config/seriler.json ve log/paylasilanlar.json bağlayıcıdır.
2. Her bilgi açılan bir kaynak sayfasında açıkça geçmeli; önemli bilgileri iki kaynakla teyit et. Uydurma yok. Karşılaşmalarda gün, saat (TSİ) ve yayın kanalı; kanal bulunamazsa yazma ve önizlemede belirt.
3. Haber dili (PRENSIPLER 10): gelecek olaylar "-acak/-ecek" ile. Başlıklar kısa, tek satır hedefli.
4. Görsel: yalnızca `pipeline/render.py`. UYARI kalmayana kadar düzelt, PNG'lere bakıp PRENSIPLER kontrol listesini uygula. Commit + push (main).
5. Açıklama metni: 1-2 kısa, ilgi çekici cümle + okura soru + 4-6 hashtag. Kaynak linki YOK.
6. Önizleme: SendUserFile ile görseller; SendUserMessage ile başlık satırı ("**Forkas Arena · <görev adı> · <tarih>**"), açıklama metni ve AYRI bir "Kaynaklar" listesi (yalnızca Buğra için). Sonuna: "Revize varsa yaz, yayın için YAYINLA yaz." Ardından kısa PushNotification.
7. Buğra açıkça "YAYINLA" yazmadan hiçbir yayın aksiyonu çalıştırma. Birden fazla görev onay bekliyorsa Buğra hangisini kastettiğini belirtmezse sor.
8. Yayın: Windsor.ai (ToolSearch ile yükle), connector instagram, hesap 17841473778064797; post create_carousel_post (image_urls), hikâye create_story (image_url); görsel linki https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol> (JPEG). is_ai_generated gönderme.
9. log/paylasilanlar.json'a ekle (tarih, seri, konu, tur, media id, dosya), commit + push, tek satır özet.
10. Yapacak iş yoksa (maç yok, haber yok) Buğra'ya mesaj atma; tek satır not düş ve bitir (0. adım yine yapılmış olmalı).
