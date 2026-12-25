# Forkas Arena · Reels Taslağı (25 Aralık 2026)

Amaç: Hesabı büyütmek (izlenme, takipçi), ileride reklam geliri, platform ödemeleri ya da sponsorluk.
Kural: Buğra hiçbir uygulamayla uğraşmaz. Fikir sohbette verilir; video burada üretilir, Instagram'a buradan yüklenir.

---

## 1. Neyi ölçüyoruz?

Instagram, Reels'i en çok şu üç ölçüte göre yeni kişilere gösteriyor:

| Ölçüt | Ne demek | Hedef |
|---|---|---|
| **İlk 3 saniyede kalma** | Kaydırmadan izlemeye devam edenlerin oranı | %60'ın üstü |
| **İzlenme oranı / tekrar izleme** | Videonun ne kadarı izlendi, başa sarıldı mı | %70'in üstü (25–35 sn video için) |
| **Paylaşma ve kaydetme** | DM'den arkadaşa gönderme en değerli sinyal | Her videoda paylaşmaya değer bir an |

Beğeni ve yorum ikinci planda. Bu yüzden videoyu **kısa tutuyoruz (25–35 sn)** ve **sonu başa bağlanıyor**, böylece izleyen tekrar izliyor.

---

## 2. Format

- **Boyut:** 1080×1920 (9:16), 30 kare/sn, MP4 (H.264 + AAC).
- **Süre:** 25–35 saniye. Hikâye uzunsa en fazla 45 sn.
- **Güvenli alan:** Instagram'ın düğmeleri ekranın üstünü ve altını kapatıyor.
  - Üst 220 px'e önemli yazı konmaz.
  - Alt 420 px'e de konmaz (açıklama ve ses çubuğu orada).
  - Sağdaki 140 px'te beğeni düğmeleri var.
- **Kapak (önizleme karesi):** Ayrı bir kapak görseli yapılır. Büyük skor ve tek bir kelime ("3-0'DAN 3-3!"). Profil ızgarasında 4:5 göründüğü için yazılar ortada durur.

---

## 3. Kanca (ilk 1,5 saniye)

Kanca, izleyicinin videoyu kaydırıp geçmesini önleyen ilk cümle ve ilk görüntü. Kurallarımız:

1. **İlk karede hareket ve yazı aynı anda olur.** Siyah ekranla ya da logoyla başlanmaz.
2. **Merak boşluğu açılır, cevap verilmez.** Örnekler:
   - "Devre arası 0-3… ve taraftar takımı tribüne çağırdı."
   - "Bu maçı 45 dakika boyunca kimse kurtaramaz sandı."
   - "60 sayı attı… ve yine de kaybetti."
3. **Rakamla açılır.** Rakam göz durdurur (0-3, 11 saniye, 60 sayı).
4. **Kanca yazısı en fazla 7 kelime olur,** ekranın tam ortasında ve büyük durur.

---

## 4. Hikâye yapısı (5 bölüm)

| Saniye | Bölüm | Ne olur |
|---|---|---|
| 0–2 | **Kanca** | Şok rakam ve cümle |
| 2–8 | **Bağlam** | Ne maçı, ne zaman, ne önemi var (tek cümle) |
| 8–18 | **Gerilim** | İşler kötü gidiyor; skor tabelası her golde sarsılır |
| 18–28 | **Dönüm** | Geri dönüş anı; tempo hızlanır, müzik yükselir |
| 28–33 | **Kapanış ve döngü** | Son skor ve soru ("Sen o gün tribünde miydin?"). Son kare ilk kareye bağlanır |

---

## 5. Ekran yazısı: kelime kelime çıkan sarı altyazı

İstediğin görüntüyü (önünde sarı bir yazının döndüğü) şöyle yapıyoruz:

- **Font:** Kalın, dar bir yazı tipi (Anton ya da Inter Black). Hep BÜYÜK HARF, Türkçe İ ile.
- **Renk:**
  - Normal kelimeler beyaz, o an söylenen kelime **sarı (#FFD60A)**.
  - Kelimelerin etrafında 6 px siyah kontur ve hafif gölge var; arka plan ne olursa olsun okunur.
- **Hareket:**
  - Kelimeler sesle senkron, tek tek belirir.
  - Vurgulu kelime %15 büyüyüp geri küçülür ("pop" efekti).
  - Önemli rakamlar (0-3, 89') tek başına ekranı kaplar.
- **Konum:** Ekranın 1/3 aşağısı (y ≈ 1100–1300 px), güvenli alanın içi.
- **Sessiz izleyen için:** İzleyicilerin çoğu videoyu sessiz izliyor. Bu yüzden ses olmasa da hikâye yazıdan tam anlaşılmalı.

---

## 6. Ses

- **Müzik:** Telifsiz, ticari kullanıma izinli parçalar (ör. Pixabay Müzik).
  - Gerilimde alçak, dönüş anında yükselen sinematik ya da epik bir parça seçilir.
  - Golde kısa bir "vuruş" sesi eklenir.
- **Seslendirme (anlatıcı sesi):** İki seçenek var.
  1. **Yapay zekâ sesi:** Google'ın Türkçe sinir ağı sesi (en doğal olanı). Bunun için bir Google Cloud API anahtarı gerekiyor, bir kez girilir. *(Ücretsiz sesler bu ortamdan erişilemiyor, denedim.)*
  2. **Sessiz anlatım:** Sadece müzik ve sarı altyazı. Spor sayfalarında çok yaygın ve hemen başlayabiliriz.
- **Trend sesler hakkında not:** Instagram'ın kendi müzik kütüphanesindeki trend sesler API ile eklenemiyor. Sesi videonun içine biz gömüyoruz.

---

## 7. Görüntü ve telif

- **Maç yayın görüntülerini (UEFA, beIN, TRT) kullanmıyoruz.**
  - Instagram bu görüntüleri otomatik tanıyor (Rights Manager).
  - Sonuç: video sessize alınır ya da kaldırılır, hesap "telif ihlali" uyarısı alır ve keşfette gösterilmez. Para kazanma da kapanır.
  - Bu, büyüme hedefimizin tam tersi.
- **Kullanacaklarımız:**
  1. **Telifsiz fotoğraflar** (Wikimedia Commons, CC lisanslı): Fotoğraf yavaşça yakınlaşır ve kayar (Ken Burns efekti), üstte hareketli toz ve ışık olur. Durağan fotoğraf, video gibi hissettirir.
  2. **Telifsiz stok videolar** (Pixabay, Commons): Stadyum, tribün, meşale, top, şehir görüntüleri.
  3. **Kendi hareketli grafiklerimiz:**
     - Skor tabelası her golde sarsılır.
     - Dakika çizgisi akar.
     - Saha üzerinde golün nereden geldiği çizilir.
     - Arma ve forma renkleri kullanılır.
     - Hepsi bizim, hepsi telifsiz.
- **Kaynak satırı:** Fotoğraf atfı son karede küçük yazıyla verilir (CC lisansının şartı).

---

## 8. Üretim hattı

1. Buğra sohbette konuyu söyler ("Beşiktaş–Benfica geri dönüşü").
2. **Araştırma:** Skor, dakikalar ve olaylar iki kaynakla doğrulanır (mevcut kuralımız).
3. **Senaryo:** Saniye saniye metin ve görsel listesi. *İlk videolar Buğra'nın onayına gelir.*
4. **Sahneler:** HTML ve CSS ile hazırlanır. Tarayıcıda (Playwright) kare kare kaydedilir; bu, şu an görselleri ürettiğimiz sistemle aynı.
5. **Birleştirme:** ffmpeg ile müzik, ses ve altyazı eklenir, MP4 çıkar (bu ortamda kurulu, denendi).
6. **Önizleme:** Video ve kapak Buğra'ya gönderilir.
7. **Yayın:**
   - Windsor `create_video_post` ile Reels olarak yayınlanır.
   - **Deneme Reels seçeneği:** Önce sadece takip etmeyenlere gösterilir. İyi performans gösterirse takipçilere de otomatik açılır. Yeni hesap için ideal.
8. **Ölçüm:** 48 saat sonra izlenme ve izlenme süresi Windsor'dan okunur, bir sonraki video buna göre ayarlanır.

---

## 9. Yayın ritmi ve açıklama

- **Sıklık:** Haftada 3 Reels (ör. Salı, Perşembe, Pazar), saat 20.00–21.30 arası.
- **Açıklama:** İlk satırda ikinci bir kanca, sonra 1–2 cümle ve bir soru. Hashtag kuralımız (hashtag yok) Reels'te de geçerli. İstersen Reels için 3 konu etiketi deneyebiliriz.
- **İlk yorum:** Yayından hemen sonra sorulu bir yorum atılır (`create_comment`). Yorum tartışması başlatmak için.

---

## 10. Seri fikirleri

| Seri | İçerik | Örnek |
|---|---|---|
| **GERİ DÖNÜŞ** | İmkânsız denen geri dönüşler | Beşiktaş 3-3 Benfica (2016), İstanbul 2005 |
| **TRİBÜN ANLARI** | Taraftarın maçı değiştirdiği anlar | Devre arasında takımı tribüne çağırmak |
| **60 SANİYEDE EFSANE** | Bir sporcunun tek gecesi | Bernard King 60 sayı, Kobe 81 |
| **RAKAMLA MAÇ** | Tek rakamla anlatılan maç | 11 saniye, 0,01 saniye |

---

## 11. Örnek senaryo: GERİ DÖNÜŞ #1, Beşiktaş 3-3 Benfica

*(Bilgiler iki kaynakta doğrulandı: Hürriyet, Fanatik, Sabah, Fotomaç. Quaresma'nın penaltı dakikası (82'/83') ve Aboubakar'ın golünün dakikası (88'/89'/90') kaynaklarda farklı; yayından önce yeniden kontrol edilecek.)*

- **Maç:** 23 Kasım 2016, Şampiyonlar Ligi grup maçı, Vodafone Arena.
- **Benfica golleri:** Guedes 10', Semedo 25', Fejsa 31'. İlk yarı 0-3.
- **Beşiktaş golleri:** Cenk Tosun 58', Quaresma (penaltı), Aboubakar 89'. Maç 3-3 bitti.

| Sn | Görüntü | Ekran yazısı (sarı vurgu **kalın**) | Ses |
|---|---|---|---|
| 0,0–1,8 | Skor tabelası "BJK 0 – 3 BEN" titreyerek gelir, kırmızı alarm ışığı | **DEVRE ARASI: 0-3** | Tek bir derin vuruş |
| 1,8–4,0 | Boş saha fotoğrafına yavaş yakınlaşma | Herkes maçı bitmiş sandı… | Gerilimli alt ton |
| 4,0–8,0 | Tribün fotoğrafı, kalabalık | Ama **taraftar** gitmedi. Takımı **tribüne çağırdı.** | Müzik başlar |
| 8,0–12,0 | Dakika çizgisi: 10' 25' 31' kırmızı noktalar | 31 dakikada **3 gol** yemişlerdi. | |
| 12–16 | Hızlı geçişler, "İKİNCİ YARI" yazısı | Sonra ikinci yarı başladı. | Tempo artar |
| 16–19 | Skor tabelası 1-3, sarsılma | **58'** Cenk Tosun | Gol vuruşu |
| 19–22 | Skor tabelası 2-3 | **Penaltı:** Quaresma | Gol vuruşu |
| 22–26 | Ekran kararır, saat 88'… 89' sayar | Son dakikalar… | Müzik durur, tek kalp atışı |
| 26–29 | Skor tabelası 3-3 patlar, konfeti, ekran sarsılır | **89' ABOUBAKAR** | Müzik zirve |
| 29–33 | Final skoru ve soru | **0-3'TEN 3-3!** Sen o gece neredeydin? | Müzik söner, ilk vuruşa bağlanır (döngü) |

**Kapak:** "0-3 → 3-3" büyük rakam, Beşiktaş arması, sarı "GERİ DÖNÜŞ" etiketi.

**Açıklama taslağı:**
> 🦅 Devre arası 0-3 gerideydiler, taraftar takımı tribüne çağırdı.
>
> 23 Kasım 2016'da Vodafone Arena'da Benfica ilk yarıda 3 gol attı. İkinci yarıda Cenk Tosun, Quaresma ve son dakikada Aboubakar'ın golleriyle Beşiktaş maçı 3-3'e getirdi. 💬 Sence Türk takımlarının Avrupa'daki en büyük geri dönüşü hangisi?
>
> Kaynak: Hürriyet, Fanatik, Sabah

---

## 12. Senin kararını bekleyenler

1. **Ses:** Google sesiyle anlatım mı (anahtar gerekiyor), yoksa sadece müzik ve sarı altyazı mı?
2. **İlk video:** Beşiktaş–Benfica ile mi başlayalım?
3. **Sıklık:** Haftada 3 uygun mu?
4. **Deneme Reels:** İlk videolar önce takip etmeyenlere gösterilsin mi?

---

## DURUM: RAFTA (25 Aralık 2026)

Buğra: "rafa kaldır". Reels üretimi durduruldu; yeni Reels hazırlanmaz, yayınlanmaz. Buğra tekrar isterse buradan devam edilir.

Denenenler ve dersler (posts/2026-12-25/reels-geri-donus-1/):
- Grafik + sentez müzik sürümü; Piper (tr_TR-dfki-medium) anlatımlı sürüm; telifsiz temsili tribün görüntülü sürüm (FCUFAN/Commons). Buğra: "çok kötü".
- Sorunlar: konuyla bağı olmayan temsili görüntü; mekanik açık kaynak ses.
- Maç yayın görüntüsü (TRT/UEFA, YouTube'dan yeniden yüklenmiş olsa da) KULLANILMAZ.
- İleride: Buğra'nın kendi çekimleri / kendi sesi ya da görüntü gerektirmeyen formatlar (taktik animasyon, istatistik geri sayım).
