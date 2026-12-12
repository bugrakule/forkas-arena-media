# Instagram ızgara düzeni ve köşeler (Buğra, 12 Ara 2026 — köşe adları seçildi, şablon aşamasında)

Karar: Günün Menüsü + Dünün Özeti tek gönderide birleşir. Her gün TAM 3 gönderi, her sütun ayrı köşe, ayrı renk/tasarım.
Renkler logodan: mavi, beyaz (açık zemin), yeşil — profilde dikey şeritler gibi durur.

## Sütunlar (en yeni gönderi sol üstte; sabah atılan gün sonunda en sağa kayar)
- Sağ · MAVİ · ~10:00 — dünün sonuçları + bugünün maçları (kaydırmalı). Kapak: dünün en çarpıcı skoru → dünün sonuçları → bugünün maçları ve saatleri.
- Orta · BEYAZ/açık zemin · ~13:00 — tek dev rakam + altında tek cümle (istatistik). En sade; kaydedilip paylaşılmaya uygun.
- Sol · YEŞİL · ~19:00 — bilgi/tarih/hikâye ("biliyor muydun?"). Maç sonucuna bağlı değil; önceden hazırlanıp sıraya konabilir.

## Izgara kuralları
1. Her gün tam 3 gönderi, hep aynı sıra (mavi → beyaz → yeşil). Eksik gün ızgarayı kaydırır. Maç yoksa da mavi atılır ("bugün maç yok + haftanın takvimi"); beyaz ve yeşil için yedek gönderi hazır tutulur.
2. Sabitleme yok (sabitlenecekse üçü birden).
3. Kapak yazıları ortada (profil ızgarası kırpar).
4. Köşe adları ve renkleri değişmez.
5. Tüm sporlar: adlar futbola özgü olmamalı.

## Köşe adı adayları (Sol yeşil | Orta beyaz | Sağ mavi)
1. Soyunma Odası | Dev Ekran | Basın Tribünü (öne çıkan öneri)
2. Arka Sayfa | Rakamlar Köşesi | Manşet
3. Uzatma Dakikaları | Pozisyon | İlk Düdük
4. Tozlu Raflar | Rakam Laboratuvarı | Sabah Baskısı
5. Kulis | Röntgen | Brifing
6. Kimse Anlatmadı | Sayılar Yalan Söylemez | Dün Gece, Bu Akşam
7. Arşiv Görüntüsü | Tekrar İzle | Canlı Yayın
8. Arena Wiki | Arena Metrik | Arena Nabız
9. Kenar Çizgisi | Orta Saha | Başlama Vuruşu
10. Taktik Tahtası | Isı Haritası | Isınma Turu

## Sıradaki iş
Üçlü seçimi → üç kapak şablonu → otomasyon talimatlarının (gorevler/) bu düzene göre güncellenmesi.

## Kararlar (Buğra, 12 Ara 22:10)
- Ek postlar: yeni düzende tarihi anlar dahil ek post YOK; yalnız hikâye, ertesi sabah mavi gönderiye girer.
- Geçiş: şablonlar hazır olana kadar eski düzen sürer (08:47 Dünün Özeti postu + Günün Menüsü postu).
- Köşe adları (KESİN, 12 Ara 22:34): Sol yeşil = PERDE ARKASI · Orta beyaz = DEV EKRAN · Sağ mavi = ARENA BÜLTEN.
- Kapaklar SABİT format: köşe adı büyük ve hep aynı yerde (üstte, ortalı) + altında köşe alt başlığı; ortada günün ÖZET bilgisi (mavi: tarih + dünün en çarpıcı skoru + bugünün en büyük maçı; beyaz: dev rakam + tek cümle; yeşil: yıl/rakam + tek cümle bilgi). Taslak kod: docs/izgara/kapak-taslak.py

- Tasarım akımları (12 Ara): Arena Bülten = NEOKLASİK (23:18 kararı; önce retro denendi), Dev Ekran = İsviçre stili, Perde Arkası = Art Deco. Şablonlar: pipeline/izgara.py
