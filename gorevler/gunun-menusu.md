# Sabah: Dünün Özeti × Günün Menüsü (2 kaydırmalı post)
Hatırlatma metni: `[Forkas Arena · Sabah] gorevler/_ortak.md ve gorevler/gunun-menusu.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 09:47.

9 Aralık 2026 kararı: her sabah YALNIZCA iki kaydırmalı (carousel) post çıkar. Reel ve sabah hikâyesi yok (gün içi Gündem hikâyeleri devam eder).

## 1) Dünün Özeti (seçim listesi YOK)
- log/paylasilanlar.json'dan DÜNÜN tarihli hikâyeleri (tur story) sırasıyla al; spec'lerini ilgili posts/<dün>/<klasör>/spec.json dosyalarından bul. Duyuru/tanıtım kartlarını (ör. "... yayında") alma.
- Dünkü hikâye bir maçı ya da süren bir olayı önceden duyurduysa (ör. "Bu akşam AEK–Galatasaray", "12. oyun bugün"), o kartın yerine SONUÇ kartı koy: skor/sonuç iki kaynakla teyitli; `type: story, format: post`, number = skor, title = "Ev – Deplasman", text tek cümle, info = goller / kırmızı kart vb.
- Diğer hikâyeler aynen `format: "post"` eklenerek yeniden çizilir (1080x1350).
- Kapak: `type: cover`, tag/title "Dünün Özeti", kicker dünün tarihi, highlights en çok 4 [rakam, etiket].
- Klasör: posts/YYYY-MM-DD/dunun-ozeti/ (bugünün tarihi). En fazla 10 slayt. Dün hikâye yoksa bu postu atla.

## 2) Günün Menüsü
- Seçim (_ortak 2): bugünün en önemli 10 olayını tüm sporlardan listele (saat TSİ, kanal); Dünün Özeti önizlemesiyle AYNI mesajda gönder ve numaraları bekle. Gün/saat/kanal iki kaynakla teyitli. Pazartesi haftanın büyük olaylarını da ekle.
- Slaytlar: kapak (`cover`, title "Günün Menüsü", kicker bugünün tarihi, highlights: saat + maç) + seçilen olaylar. Maçlar için `spotlight` (comp, home, away, info [Saat, Kanal, Stat], points) ya da aynı spordan çok maç varsa `fixtures`/`compact`. Klasör: posts/YYYY-MM-DD/gunun-menusu/.

## Yayın
- Önizleme: iki postun görselleri + her biri için açıklama (1-2 cümle + soru, hashtag yok) + Kaynaklar. "Revize varsa yaz, yayın için YAYINLA yaz."
- YAYINLA → önce Dünün Özeti, sonra Günün Menüsü: create_carousel_post (image_urls, caption). Log'a tur "post".
