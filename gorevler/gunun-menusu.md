# Sabah: Dünün Özeti × Günün Menüsü (tek kaydırmalı post, 2 sayfa)
Hatırlatma metni: `[Forkas Arena · Sabah] gorevler/_ortak.md ve gorevler/gunun-menusu.md talimatlarını uygula.`
Sonraki çalıştırma: yarın 09:47.

9 Aralık 2026 kararı: her sabah YALNIZCA bir kaydırmalı post çıkar; 1. sayfa Dünün Özeti, 2. sayfa Günün Menüsü. HER BİRİ TEK SAYFA (örnek: posts/2026-12-09/sabah/spec.json). Reel ve sabah hikâyesi yok (gün içi Gündem hikâyeleri devam eder).

## 1) Dünün Özeti (seçim listesi YOK)
- log/paylasilanlar.json'dan DÜNÜN tarihli hikâyeleri (tur story) sırasıyla al; spec'lerini ilgili posts/<dün>/<klasör>/spec.json dosyalarından bul. Duyuru/tanıtım kartlarını (ör. "... yayında") alma.
- Dünkü hikâye bir maçı ya da süren bir olayı önceden duyurduysa (ör. "Bu akşam AEK–Galatasaray", "12. oyun bugün"), o kartın yerine SONUÇ kartı koy: skor/sonuç iki kaynakla teyitli; `type: story, format: post`, number = skor, title = "Ev – Deplasman", text tek cümle, info = goller / kırmızı kart vb.
- Sayfa: `type: list`, tag/title "Dünün Özeti", kicker dünün tarihi, rows [[etiket, başlık, sonuç/rakam], ...] en çok 6 satır (sonuç kartı gereken olaylar skorla). Başlıklar kısa, tek satır.

## 2) Günün Menüsü
- Seçim (_ortak 2): bugünün en önemli 10 olayını tüm sporlardan listele (saat TSİ, kanal); Dünün Özeti önizlemesiyle AYNI mesajda gönder ve numaraları bekle. Gün/saat/kanal iki kaynakla teyitli. Pazartesi haftanın büyük olaylarını da ekle.
- Sayfa: `type: compact`, tag/title "Günün Menüsü", kicker bugünün tarihi, groups spora göre ({day: "Futbol", items: [[saat, karşılaşma, kanal]]}); toplam en çok 7 satır, seçilenlerden. Klasör: posts/YYYY-MM-DD/sabah/ (iki sayfa aynı spec'te).

## Yayın
- Önizleme: iki sayfa + tek açıklama (1-2 cümle + soru, hashtag yok) + Kaynaklar. "Revize varsa yaz, yayın için YAYINLA yaz."
- YAYINLA → tek create_carousel_post (image_urls: [Dünün Özeti, Günün Menüsü], caption). Log'a tur "post".
