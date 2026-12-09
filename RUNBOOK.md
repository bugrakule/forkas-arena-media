# Forkas Arena – otomasyon talimatı

Bu repo @forkasarena Instagram hesabının otomatik içerik hattıdır. Zamanlanmış görevler bu dosyayı okuyup uygular.

## Kurallar (her çalışmada)
0. **`PRENSIPLER.md` bağlayıcıdır.** İçerik ve tasarım prensiplerini oku; önizlemeden önce oradaki kontrol listesini uygula.
1. **Rakam uydurma.** Her sayı, isim, tarih ve sonuç bu çalışmada açılan bir kaynak sayfasında açıkça geçmeli (WebSearch + WebFetch). Doğrulayamadığın bilgiyi kullanma; gerekiyorsa daha az kartla çık.
2. **Kaynak satırı zorunlu.** Her kartın `source` alanına kaynağın adını yaz (ör. "TFF", "AA Spor").
3. **Görsel yalnızca `pipeline/render.py` ile.** Yapay zekâ görseli, fotoğraf, kulüp/lig logosu kullanma. `is_ai_generated` gönderme.
4. **Tarafsız ton.** Hakem/federasyon kavgasına girme, bir kulübü kayırma.
5. **Tekrar yok.** `log/paylasilanlar.json` içindeki konuları tekrarlama; paylaşınca kaydı ekle.
6. **Onay modu.** Paylaşmadan önce kullanıcıya önizleme gösterip "Revize varsa yaz, yayın için YAYINLA yaz." de. Revize isterse yapıp tekrar göster. Kullanıcı açıkça **YAYINLA** yazmadan Windsor'da hiçbir yayın aksiyonu çalıştırma.
7. **Yayın kanalı.** Her karşılaşmada (maç kartı, fikstür satırı, spotlight, hikâye) yayın kanalı yazılır (ör. "beIN SPORTS 1", "ATV, A Spor"). Kanal açılan bir kaynakta açıkça geçmeli; kaynaklar çelişiyorsa ya da bulunamazsa kanalı yazma ve kullanıcıya önizlemede belirt.
8. **Gündem.** Gündem çalışmasında bulunan tüm haberler önemliden önemsize numaralı liste (başlık + tek cümle + link) olarak gönderilir; yalnızca kullanıcının seçtiği numaralar hazırlanır.

## Günlük akış (7 Aralık 2026'dan itibaren)
- **Sabah 08:47 – Dünün Özeti:** dünün tüm önemli sonuçları, kaydırmalı post (gorevler/dunun-ozeti.md).
- **Günün Menüsü — iş günleri 09:47, hafta sonu ve resmi tatiller 11:47:** bugünün programı, carousel (gorevler/gunun-menusu.md).
- **Özel günler — bir önceki akşam 21:47 hazırlık, günün 00:01inde onaysız yayın:** gorevler/ozel-gun.md, config/ozel-gunler.json.
- **Gün boyu – Gündem:** 10:07, 13:07, 16:07, 19:07, 22:07 taraması, hikâye.
- Akşam Günün Özeti kaldırıldı (9 Aralık 2026).
Ayrıntılar `config/seriler.json` › `gunluk_akis`. Eski tema serileri `tema_serileri_beklemede` altında; kullanıcı istemedikçe kullanma.

## Akış
1. Bugünün gününü ve çalışmanın sabah mı akşam mı olduğunu bul, `config/seriler.json` › `gunluk_akis` içinden formatı oku.
2. Kaynakları tara, kullanılacak bilgileri kaynak linkleriyle not al.
3. `posts/YYYY-MM-DD/<slug>/spec.json` yaz (slug: `sporda-bugun`, `bu-hafta`, `gunun-ozeti`, hikâyeler için `<slug>-hikaye`) (render.py v2 slayt türleri: cover, fixtures, compact, spotlight, stat, list, text, story; alanlar render.py başındaki açıklamada).
4. `python3 pipeline/render.py posts/.../spec.json posts/.../` ile JPEG'leri üret. Komut `UYARI` basarsa (taşma, kesilme, büyük boşluk) düzelt ve yeniden üret; sonra PNG'lere bakarak PRENSIPLER kontrol listesini uygula.
5. Açıklama metnini (caption) yaz: 1-2 kısa, merak uyandıran cümle + okura soru. Hashtag YOK. Kaynak linki YOK (kaynaklar görselde). Kaynak linklerini yalnızca kullanıcıya gönderilen önizleme mesajında listele.
6. Commit + push (`main`). Görsel linki: `https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol>`.
7. Kullanıcıya önizlemeyi (PNG'ler + caption + kaynaklar) gönder: "Revize varsa yaz, yayın için YAYINLA yaz." Revizeleri uygula, tekrar göster.
8. Kullanıcı YAYINLA yazınca Windsor: carousel için `instagram` › `create_carousel_post` (image_urls), tek görsel için `create_image_post`, hikâye için `create_story`; hesap id: 17841473778064797.
9. `log/paylasilanlar.json`a tarih, seri, konu, media id ekle; commit + push.

## Görsel ölçüleri
- Post: 1080×1350 (4:5) · Hikâye: 1080×1920 (9:16) · JPEG ≤ 8 MB.

- Takvim içeriklerinde `fixtures` (ayrıntılı: turnuva, saat, karşılaşma, yer/aşama + yayın kanalı `note` içinde) ya da `compact` (tam fikstür) kullan; büyük maç için `spotlight`. Tarih her zaman gün adıyla.
