# Gündem — HİKÂYE taraması (07:07'den 01:07'ye 2 saatte bir)
Hatırlatma metni: `[Forkas Arena · Gündem] gorevler/_ortak.md ve gorevler/gundem.md talimatlarını uygula.`
Sonraki çalıştırma: 07:07, 09:07, 11:07, 13:07, 15:07, 17:07, 19:07, 21:07, 23:07, 01:07 saatlerinden şu andan sonraki ilki (01:07'den sonra: 07:07).

Yalnızca HİKÂYE (Buğra, 12 Ara): ızgarada günde tam 3 post var; Gündem post ATMAZ. Tarihi anlar dahil her şey hikâye; ertesi sabah Arena Bülten'e girer.
- Son 2 saatte çıkan spor haberlerini tara (seriler.json › gundem_kaynaklari; açılmazsa arama sonuçlarındaki haber sayfaları). Ağırlık Türk sporu; dünyadan büyük olaylar. Paylaşılmışları alma (log son kayıtlar).
- _otomatik.md › 3 önceliğiyle seç; tarama başına 0–3 hikâye, birden çoksa ~5 dk arayla. Kayda değer yoksa paylaşma.
- HİKÂYE TASARIMI v4 (Buğra, 13 Ara 16:55): `python3 pipeline/v4/hikaye.py spec.json out/` (1080×1920). Türler: sonuc (maç sonucu), flas (son dakika / olay / dövüş / rekor — dev rakam + künye), macOnu (maç önü / derbi günü), liste (toplu sonuç / günün maçları), arsiv (tarihte bugün). Alanlar ve örnekler: pipeline/v4/hikaye.py başı + posts/onizleme-v4/hikaye/spec.json. Eski render.py hikâyeleri kullanılmaz.
- KAÇIRMA (Buğra, 13 Ara 16:55 — Diego Lopes'in tek yumrukla nakavtı kaçırıldı): her taramada Türkiye dışı büyük olaylar için ayrıca ara: UFC/MMA ve boks (ana kart, unvan maçı, nakavt), NBA, F1, tenis (Grand Slam/finaller), EuroLeague, Avrupa'nın büyük ligleri, olimpik sporlar. Gece biten Amerika etkinliklerini (UFC, NBA, boks) 07:07 ve 09:07 taramasında özellikle kontrol et.
- 01:07 çalıştırmasında raporun ve bildirimin sonuna ekle: "Günün işleri bitti — /compact çalıştırabilirsin." (Claude /compact komutunu kendisi çalıştıramaz.)

- TEKİL MAÇ SKORU (Buğra, 14 Ara): tek maçın skoru hikâyede `macOnu` formatıyla (çaprazdan ikiye bölünmüş, arkada büyük logolar) paylaşılır; ortada saat yerine skor yazar (`time: "2–1"`). GOLLER ZAMAN ÇİZGİSİNDE (Buğra, 15 Ara): goller `info` kutularına AYRI AYRI yazılmaz; `events: [[dk, "h"|"a", oyuncu], …]` ile MAÇIN AKIŞI çizgisinde gösterilir (aynı takımın golleri tek satırda toplanır). Ek bilgi (sıra, stat) `note` satırına. Haftanın son maçından sonra Süper Lig `puan` hikâyesi de paylaşılır.
- HİKÂYEDE FOTOĞRAF (Buğra, 16 Ara): önemli olaylarda hikâyeye arka plan fotoğrafı konur (spec `"foto": "<brand/foto dosyası>"`, `"foto_kaynak"`). Skor hikâyesinde tercihen maçın adamının, yoksa kazanan takımın/stadın fotoğrafı. Her hikâyede zorunlu değil ama mümkünse kullanılır.
- GÜVENLİ ALAN (Buğra, 16 Ara): ön katman yatayda tam genişlik kullanır, üst 220 / alt 270 px boş kalır (çizgiler ve mesaj alanı); yazılar küçültülüp sıkıştırılmaz.
- SPORA GÖRE ARKA PLAN (Buğra, 16 Ara): basketbol hikâyesinde futbol sahası/stadyum olmaz. hikaye.py `spor()` etiket+comps'tan sporu çıkarır (EuroLeague/EuroCup/NBA/BCL → salon-basketbol; CEV/FIVB → salon-voleybol; UFC/tenis/F1 → yayın); emin olmak için spec'e `"spor": "basketbol"` yaz. Yayından önce arka planın sporla uyduğunu gözle kontrol et.
- TÜRKÇE TAKIM ADI + DOĞRU ARMA (17 Ara): logo kütüphanesinde Türkçe ad başka branşın armasına gidebilir ("Kızılyıldız" → basketbol KK armasi). Futbolda logoyu doğru adla al ("Red Star Belgrade"), ekranda Türkçe adı `home_ad` / `away_ad` ile yaz.

**VOLEYBOL ETİKETİ (17 Ara):** "CEV Şampiyonlar Ligi" etiketi UEFA Şampiyonlar Ligi logosunu çekiyordu; `comps_for` artık cev/voleybol/fivb içeren etikete logo koymaz. Yanlış branş logosu asla kullanılmaz.

**TAKIM RENKLERİ (Buğra, 18 Ara):** maç hikâyesindeki (macOnu) çapraz iki renk takımların ana renkleridir: sol yarı ev sahibi, sağ yarı deplasman. Renkler config/takim-renkleri.json'da ([ana, ikinci]); benzer renkli iki takımda deplasman ikinci rengini alır. Render "UYARI: takım rengi yok" derse kulübün resmî rengini dosyaya ekle ve yeniden üret.

**MAÇIN AKIŞI v2 (Buğra, 18 Ara):** yeşil "ilk gol–son gol" şeridi kaldırıldı. Yeni akış: 0–90 ekseni; ev sahibi golleri eksenin üstünde, deplasman golleri altında, takım logolu rozet + dakika; eksende o anki skor (1-0, 1-1…); 45'te kesikli İY çizgisi; başlıkta "İY x-y · MS x-y"; altta iki sütun golcü listesi (tam ad + dakika). Yakın dakikalı goller yana açılır, eğik çizgiyle gol anına bağlanır. Rozet çerçeveleri takım renkleri (config/takim-renkleri.json).
