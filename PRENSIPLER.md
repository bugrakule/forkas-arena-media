# Forkas Arena – İçerik ve tasarım prensipleri

Bu dosya bağlayıcıdır. Her post ve hikâye, kullanıcıya gösterilmeden önce aşağıdaki kontrol listesinden geçer.

## 1. Temel ölçüt
Kart **3 saniyede anlaşılmalı** ve kaydırırken durdurmalı. Okur bağlamı bilmiyor varsay: kart kendi başına anlam taşımalı.

## 2. İçerik prensipleri
1. **Her öğe beş soruya cevap verir:** Ne? Kim? Ne zaman (gün adı + tarih + saat)? Nerede? Neden önemli? Karşılaşmalarda ayrıca: **Hangi kanalda?**
2. **Çıplak sayı yok.** Her sayının birimi ya da etiketi olur: "8" değil "Salı 8 Aralık"; "34" değil "34 puan".
3. **Tarih her zaman gün adıyla:** "Salı 8 Aralık · 23.00 TSİ". Saat dilimi farklıysa açıkça yaz ("Las Vegas yerel saati").
4. **Bağlam cümlesi:** Maç ya da rakam neden önemli? (puan durumu, seri, rekor, ilk kez olan bir şey). Bağlam da kaynakta geçmeli.
5. **Kısaltma yok.** Turnuva ve takım adları açık yazılır (ŞL yerine Şampiyonlar Ligi). Yer darsa kısa ama herkesin bildiği ad (Rizespor) kullanılır.
6. **Kartta tek mesaj.** Kapak merak uyandırır ve ne vaat ettiğini söyler; her iç kart tek bir konu taşır.
7. **Yeterlilik:** Takvim içeriği haftanın/günün tamamını kapsar; "öne çıkanlar" yazıp yarım liste verme. Sığmıyorsa kartı böl.
8. **Kaynak ve doğruluk** RUNBOOK kurallarına göre (uydurma yok, iki kaynakla teyit, kaynak satırı).
9. **Ton:** tarafsız, enerjik, kısa cümleler. Ünlem ve abartı ölçülü.

## 3. Tasarım prensipleri
1. **Hiyerarşi:** üst bilgi (marka + seri etiketi) → bağlam satırı (tarih/kapsam) → başlık → içerik → alt bilgi (kaynak, sayfa no, "Kaydır").
2. **İçerik yukarıdan başlar,** sayfayı dengeli doldurur. Dekor içerik alanını yemez; büyük dekoratif şekiller, metnin kaçmak zorunda kaldığı boş alanlar yok.
3. **Okunabilirlik:** gövde metni post'ta en az 32 px, ikincil bilgi (etiket, kaynak) en az 24 px; hikâyede +4 px. Yüksek kontrast (koyu zemin üzerinde beyaz/açık).
4. **Başlık en fazla 2 satır;** satır içi taşma, kesilen yazı, üst üste binme yok.
5. **Renk kodu tutarlı:** turnuva/spor etiketleri her zaman aynı renk (render.py › COMP_COLORS).
6. **Carousel:** her kartta ilerleme noktaları; kapak ve iç kartlarda "Kaydır →", son kartta okura soru.
7. **Hikâye güvenli alanı:** üst ve alt 250 px'te önemli bilgi yok.
8. **Görsel malzeme:** yalnızca `pipeline/render.py`; fotoğraf, kulüp/lig logosu, yapay zekâ görseli yok.

## 3b. Görsel dil (v3, 7 Aralık 2026)
- Koyu lacivert zemin, sağ üstte yeşil, sol altta mavi yumuşak ışık; ince ızgara dokusu. Düz renk blokları ve büyük dekoratif daireler yok.
- Başlıklar Inter Display (900), gövde Inter, saat ve büyük rakamlar Anton.
- Bilgi, ince kenarlı yarı saydam kartlarda; kartlar arasında en az 12-18 px, bölümler arasında 30 px üstü boşluk. Yazılar birbirine yapışmaz; satır aralığı gövdede 1.4-1.5.
- Maç kartı: solda saat + gün (ayrı sütun), sağda renkli turnuva etiketi, karşılaşma, yer/aşama.
- Büyük rakamın yanında birimi (gol, puan) yazılır; etiket "gol: …" gibi önekle başlamaz.
- Bir kartta en fazla 4-5 maç kartı ya da 5-6 sıkı satır; fazlası yeni karta bölünür. Kart yarı boş kalırsa bağlam maddeleri (puan durumu vb.) eklenir.
- Alt bilgi: kaynak solda, "Kaydır →" ve ilerleme noktaları sağda.

## 4. Yayına göndermeden önce kontrol listesi
- [ ] Her kart bağlamsız okunduğunda anlaşılıyor mu?
- [ ] Çıplak sayı, gün adı olmayan tarih, kısaltma var mı?
- [ ] Her öğede ne/kim/ne zaman/nerede/neden var mı? Karşılaşmalarda yayın kanalı var mı?
- [ ] Taşan, kesilen, üst üste binen ya da 24 px'ten küçük yazı var mı?
- [ ] Sayfa dengeli dolu mu, büyük boşluk kalmış mı?
- [ ] Kaynak satırı ve ilerleme noktaları her kartta var mı?
