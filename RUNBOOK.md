# Forkas Arena – otomasyon talimatı

Bu repo @forkasarena Instagram hesabının otomatik içerik hattıdır. Zamanlanmış görevler bu dosyayı okuyup uygular.

## Kurallar (her çalışmada)
0. **`PRENSIPLER.md` bağlayıcıdır.** İçerik ve tasarım prensiplerini oku; önizlemeden önce oradaki kontrol listesini uygula.
1. **Rakam uydurma.** Her sayı, isim, tarih ve sonuç bu çalışmada açılan bir kaynak sayfasında açıkça geçmeli (WebSearch + WebFetch). Doğrulayamadığın bilgiyi kullanma; gerekiyorsa daha az kartla çık.
2. **Kaynak satırı zorunlu.** Her kartın `source` alanına kaynağın adını yaz (ör. "TFF", "AA Spor").
3. **Görsel yalnızca `pipeline/render.py` ile.** Yapay zekâ görseli, fotoğraf, kulüp/lig logosu kullanma. `is_ai_generated` gönderme.
4. **Tarafsız ton.** Hakem/federasyon kavgasına girme, bir kulübü kayırma.
5. **Tekrar yok.** `log/paylasilanlar.json` içindeki konuları tekrarlama; paylaşınca kaydı ekle.
6. **Onay modu.** Paylaşmadan önce kullanıcıya önizleme gösterip onay iste. Onay gelmeden Windsor'da yayın aksiyonu çalıştırma.

## Günlük akış (7 Aralık 2026'dan itibaren)
- **Sabah 08:41 – Sporda Bugün:** o günün spor olayları (salı-pazar).
- **Pazartesi sabahı – Bu Hafta:** haftanın tüm spor olayları; o sabahın Sporda Bugün'ü yerine geçer.
- **Akşam 23:17 – Günün Özeti:** o gün biten maçların sonuçları.
Ayrıntılar `config/seriler.json` › `gunluk_akis`. Eski tema serileri `tema_serileri_beklemede` altında; kullanıcı istemedikçe kullanma.

## Akış
1. Bugünün gününü ve çalışmanın sabah mı akşam mı olduğunu bul, `config/seriler.json` › `gunluk_akis` içinden formatı oku.
2. Kaynakları tara, kullanılacak bilgileri kaynak linkleriyle not al.
3. `posts/YYYY-MM-DD/<slug>/spec.json` yaz (slug: `sporda-bugun`, `bu-hafta`, `gunun-ozeti`, hikâyeler için `<slug>-hikaye`) (render.py v2 slayt türleri: cover, fixtures, compact, spotlight, stat, list, text, story; alanlar render.py başındaki açıklamada).
4. `python3 pipeline/render.py posts/.../spec.json posts/.../` ile JPEG'leri üret. Komut `UYARI` basarsa (taşma, kesilme, büyük boşluk) düzelt ve yeniden üret; sonra PNG'lere bakarak PRENSIPLER kontrol listesini uygula.
5. Açıklama metnini (caption) yaz: 1-3 kısa cümle + soru, sonra kaynak linkleri, sonra 5-8 hashtag.
6. Commit + push (`main`). Görsel linki: `https://raw.githubusercontent.com/bugrakule/forkas-arena-media/main/<yol>`.
7. Kullanıcıya önizlemeyi (PNG'ler + caption + kaynaklar) gönder ve AskUserQuestion ile sor: Paylaş / Düzelt / İptal.
8. Onay gelirse Windsor: carousel için `instagram` › `create_carousel_post` (image_urls), tek görsel için `create_image_post`, hikâye için `create_story`; hesap id: 17841473778064797.
9. `log/paylasilanlar.json`a tarih, seri, konu, media id ekle; commit + push.

## Görsel ölçüleri
- Post: 1080×1350 (4:5) · Hikâye: 1080×1920 (9:16) · JPEG ≤ 8 MB.

- Takvim içeriklerinde `fixtures` (ayrıntılı: turnuva, saat, karşılaşma, yer/aşama) ya da `compact` (tam fikstür) kullan; büyük maç için `spotlight`. Tarih her zaman gün adıyla.
