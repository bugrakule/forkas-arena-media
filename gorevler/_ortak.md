# Ortak kurallar (tüm Forkas Arena görevleri)

**OTOMATİK MOD (11 Aralık 2026): seçim, format ve yayın kararlarını gorevler/_otomatik.md belirler; aşağıdaki 2, 7 ve 8. adımlar yalnızca Buğra açıkça liste/onay isterse uygulanır.**

Bu görevler Buğra ile olan TEK konuşmada çalışır (send_later hatırlatmalarıyla). Kullanıcıyla Türkçe konuş.

0. **Önce bir sonraki çalıştırmayı kur.** Görev dosyasındaki "Sonraki çalıştırma" kuralına göre `send_later` ile bir sonraki hatırlatmayı planla (Europe/Istanbul saatiyle, `at` alanında `YYYY-MM-DDTHH:MM:00[Europe/Istanbul]`). Mesaj metni: görev dosyasının en üstündeki "Hatırlatma metni". Bu adım atlanırsa zincir kopar.
1. Repo: `/home/claude/forkas-arena-media`. Yoksa `add_repo` (bugrakule/forkas-arena-media, push) ile ekleyip klonla; varsa `git pull --ff-only`. RUNBOOK.md, PRENSIPLER.md, config/seriler.json ve log/paylasilanlar.json bağlayıcıdır.
2. **Seçim adımı (Günün Özeti hariç her görevde):** İçerik hazırlamadan önce adayları tara ve Buğra'ya EN ÖNEMLİ 10 SEÇENEĞİ numaralı liste olarak gönder (kalın başlık + tek cümle özet + spor etiketi; haberse linkli, söylentiyse "iddia"). Liste çok sporlu olmalı: futbolun yanında basketbol, voleybol, tenis, F1, dövüş sporları, satranç, e-spor ve Türk sporcuların başarıları taranır; günün gerçekten öne çıkan futbol dışı olayları varsa en az 4 madde futbol dışı olur. Sonuna "Hazırlamamı istediğin numaraları yaz." ekle, kısa PushNotification at ve BEKLE. Yalnızca seçilen numaraları hazırla.
3. Her bilgi açılan bir kaynak sayfasında açıkça geçmeli; önemli bilgileri iki kaynakla teyit et. Uydurma yok. Karşılaşmalarda gün, saat (TSİ) ve yayın kanalı; kanal bulunamazsa yazma ve önizlemede belirt.
4. Haber dili (PRENSIPLER 10): gelecek olaylar "-acak/-ecek" ile. Başlıklar kısa, tek satır hedefli.
5. Görsel: yalnızca `pipeline/render.py`. UYARI kalmayana kadar düzelt, PNG'lere bakıp PRENSIPLER kontrol listesini uygula. Arka plan spora göre otomatik seçilir; slayta "sport" alanı (futbol, basketbol, voleybol, tenis, f1, dovus, satranc, espor) eklemek seçimi kesinleştirir. Commit + push (main).
6. Açıklama metni: PRENSIPLER.md madde 11'deki yapı — giriş paragrafı + emojili sayfa sayfa başlık maddeleri + 💬 soru. Hashtag YOK, kaynak linki YOK.
7. Önizleme: SendUserFile ile görseller; SendUserMessage ile başlık satırı ("**Forkas Arena · <görev adı> · <tarih>**"), açıklama metni ve AYRI bir "Kaynaklar" listesi (yalnızca Buğra için). Sonuna: "Revize varsa yaz, yayın için YAYINLA yaz." Ardından kısa PushNotification.
8. Buğra açıkça "YAYINLA" yazmadan hiçbir yayın aksiyonu çalıştırma. Birden fazla görev onay bekliyorsa Buğra hangisini kastettiğini belirtmezse sor.
9. Yayın: Windsor.ai (ToolSearch ile yükle), connector instagram, hesap 17841473778064797; post create_carousel_post (image_urls), hikâye create_story (image_url), Reel create_video_post (video_url, cover_url, share_to_feed true, caption); görsel linki https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol> (JPEG). is_ai_generated gönderme.
10. log/paylasilanlar.json'a ekle (tarih, seri, konu, tur, media id, dosya), commit + push, tek satır özet.
11. Yapacak iş yoksa (maç yok, haber yok) Buğra'ya mesaj atma; tek satır not düş ve bitir (0. adım yine yapılmış olmalı).

## Lig teması ve logosu (düstur)
Her slayta `comp` alanı yaz (Şampiyonlar Ligi, Avrupa Ligi, Konferans Ligi, Süper Lig, Milli...). render.py temayı ve varsa resmi organizasyon logosunu kendisi ekler. Ayrıntı: PRENSIPLER.md 3c.

## Logo (her görevde)
Kullanılacak her takım, milli takım, kurum ve organizasyon logosu kütüphanede olmalı. Eksikse brand/logos/KAYNAKLAR.md'deki prosedürle araştırıp ekle (önce GitHub açık repoları); eklenemeyenleri önizlemede "Eksik logolar" satırında Buğra'ya bildir.
