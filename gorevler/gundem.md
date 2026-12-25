# Gündem — HİKÂYE taraması (09:07'den 01:07'ye 2 saatte bir)
Hatırlatma metni: `[Forkas Arena · Gündem] gorevler/_ortak.md ve gorevler/gundem.md talimatlarını uygula.`
Sonraki çalıştırma: 09:07, 11:07, 13:07, 15:07, 17:07, 19:07, 21:07, 23:07, 01:07 saatlerinden şu andan sonraki ilki (01:07'den sonra: 09:07). Günün maçları hikâyesi 09:07 turunda atılır (Buğra, 25 Ara).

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

**TAM ÖZET (Buğra, 18 Ara):** "maç sonuçlarında sarı ve kırmızı kartları, oyuncu değişikliklerini de göstersek tam özet olarak harika olur". Maç sonucu hikâyesinde mümkünse goller + kartlar + değişiklikler birlikte verilir (iki kaynaktan doğrulanmış maç raporu: TFF/UEFA maç merkezi, Mackolik vb.). `events` öğesi: `[dk, "h"|"a", oyuncu, tür]` — tür: `gol` (varsayılan, yazılmazsa), `pen`, `kk` (kendi kalesine), `sari`, `kirmizi`, `ikisari`, `degisiklik` (oyuncu alanı "Giren > Çıkan"). Eksende kartlar küçük kart simgesi, değişiklikler ⇄ işaretiyle; alttaki takım sütunlarında golcüler, kartlar (simge + ad + dk) ve değişiklikler (dk · ▲ giren · ▼ çıkan). Kart/değişiklik varsa skor başlığı otomatik sıkışır. Doğrulanamayan kart/değişiklik YAZILMAZ — o zaman yalnız goller.

**GÜNÜN MAÇLARI = TÜM ÖNEMLİ LİGLER (Buğra, 19 Ara):** "bu sadece süperlig, başka liglerde önemli maçlar yok mu" — günün maçları hikâyesine Süper Lig'in yanında Avrupa'nın büyük liglerinin (Premier Lig, La Liga, Serie A, Bundesliga, Ligue 1) öne çıkan maçları da girer; saat sırasıyla, her satırda `"lig"` etiketi ve `"kanal"` (saatin altında; Buğra, 19 Ara: "kanallarını da yaz"). Üst etiket `"tag": "Futbol"`.
**LİSTE HİKÂYESİNDE BOŞLUK YOK (Buğra, 19 Ara: "aşırı boşluk var"):** satırlar güvenli alanın sonuna kadar uzar; 3–4 maçta arma ismin üstünde büyük, 5+ maçta kompakt satır. 2'den az maçla liste yapılmaz.
**LİSTE OKUNAKLILIK (Buğra, 19 Ara):** "takım yazıları daha büyük ve okunaklı olmalı, koyu logolar koyu zeminde belirsiz" — takım adları 46px (az maçta 50–52px) ve gölgeli; armalar her zaman beyaz yuvarlak zemin üstünde (Juventus, Tottenham gibi koyu armalar kaybolmaz).
**AKIŞ SÜTUNLARI AYNALI (Buğra, 19 Ara):** "sağdaki takımın adı ve logosu sağa yaslı olsa daha iyi olur" — maçın akışı altındaki deplasman sütunu sağa yaslıdır: arma en sağda, ad solunda; golcü/kart satırlarında ad sağda, dakika iç tarafta (ortaya bakan). Değişiklik satırı normal okuma sırasıyla (▲ giren ▼ çıkan) sağa yaslı, dakika iç tarafta. (pipeline/v4/hikaye.py AKIS_CSS `.s-a`)
**HABER / SON DAKİKA HİKÂYESİ FOTOĞRAFLI (Buğra, 20 Ara — KESİN):** "böyle durumlarda artık hep görsel atalım" — `flas` (son dakika, nakavt, rekor, transfer) hikâyelerinde arka planda MUTLAKA olayın fotoğrafı olur: dövüşte nakavt anı ya da kazananın sevinci, maçta gol/sevinç anı, rekorda sporcunun o anı. Yalnız serbest lisanslı (CC0 / CC BY / CC BY-SA / kamu malı; ABD hükümeti etkinlik fotoğrafları kamu malıdır) ve çözünürlüğü yeterli fotoğraf; röportaj/video ekran görüntüsü gibi olayla ilgisiz portre kullanılmaz. Uygun fotoğraf yoksa önce Commons'ta sporcunun kategorisi ve etkinlik kategorisi taranır; yine yoksa hikâye fotoğraf bulunana kadar bekletilir ve Buğra'ya bildirilir. Spec'e `"foto"` verilince `flas` otomatik fotoğraflı düzene geçer (fotoğraf üst yarıda renkli, rakam küçük; öznenin kadrajı `"foto_konum"`, ör. "center 18%"). Fotoğraf başka bir günden/etkinlikten ise kaynak satırına tarihi yazılır (ör. "kamu malı (Haziran 2026)"). Fotoğrafta siyasi/ticari pankart yazısı varsa yumuşak kenarlı bulanıklıkla gizlenir. Commons API 429 verirse küçük boy yolu çalışır: upload.wikimedia.org/wikipedia/commons/thumb/<h>/<hh>/<ad>/1280px-<ad>.

**KANALSIZ MAÇ YOK (Buğra, 20 Ara — KESİN):** "kanalı olmadan paylaşma" — günün maçları hikâyesindeki HER satırda `"kanal"` dolu olmak zorunda (kanal numarasıyla: "beIN SPORTS 1", "S Sport Plus" gibi). Kanal iki kaynakla doğrulanamayan maç hikâyeye girmez; kanalsız satırla yayın yapılmaz. Yayından önce spec'te tüm `kanal` alanları kontrol edilir.

**KARTLAR ÇİZELGEDE VE LİSTEDE (Buğra, 20 Ara — KESİN):** maç sonu hikâyesinde kırmızı kart (`"kirmizi"`, ikinci sarıdan `"ikisari"`) varsa MUTLAKA `events`e girer: çizelgede kart işareti, alttaki dakika listesinde kart simgesi + oyuncu + dakika. Sarı kartlar (`"sari"`) da doğrulanabildiğinde gösterilir. Kart dakikası/oyuncusu iki kaynakla doğrulanır; dakika çelişirse kart yine gösterilmez, nota yazılmaz — doğrulanana kadar beklenir (kırmızı kart atlanarak yayın yapılmaz).

**AKIŞ LİSTESİ DAKİKA SIRASIYLA (Buğra, 19 Ara):** "dakika sırasına göre satır sıraları da aşağı doğru gitse… 2 ve 50. dakikalar aynı satırda olmasa" — çizelgenin altındaki liste artık kronolojik: her olay (gol, kart, değişiklik) kendi satırında, yukarıdan aşağı dakika sırasıyla; ev sahibi olayı sol yarıda, deplasman olayı sağ yarıda (sağa yaslı). Aynı oyuncunun iki golü de ayrı satır. 9'dan fazla olayda satırlar sıkışır (`.olay.sik`).
- FERAH GOL LİSTESİ (Buğra, 20 Ara: "takımın altında golleri yazıyoruz… takım adıyla biraz daha boşluk… sayfanın biraz daha altını da kullanabiliriz"): skor hikâyesinde takım adı/arma satırı ile golcü satırları arasında boşluk var, gol satırları arası hafif (Buğra, 20 Ara: "goller arasını çok az daralt", takım–ilk olay boşluğu korunur); kaynak satırı biraz daha aşağıda (macOnu, events varsa). Panel uzunsa kaynak satırıyla çakışmadığını gözle kontrol et.

## TRANSFER HİKÂYESİ — ONAYLI (Buğra, 21 Ara: "onaylı paylaş"; ilk: Richarlison iddiası) (Buğra, 20 Ara: "sezon arasına giriyoruz… transfer söylentisi veya transfer haberi… bir format")
- Tür: `hikaye.py` → `"type":"transfer"`. Örnekler ve spec: `docs/transfer-ornek/` (spec.json, 01-resmi.jpg, 02-iddia.jpg).
- **RESMİ** (`"durum":"resmi"`, yeşil): yalnız kulüp resmî açıklaması veya KAP bildirimi varsa. `asama` 3. Bedel/sözleşme kulüp ya da KAP metninden alınır.
- **İDDİA** (`"durum":"iddia"`, amber): sıradan söylenti PAYLAŞILMAZ. Yalnız ciddi iddia (büyük 4 / yıldız oyuncu, olağanüstü bedel, resmî görüşme aşaması),
  en az İKİ güçlü kaynakla (ör. kulübe yakın büyük gazete + uluslararası güvenilir muhabir). Görselde "İDDİA" rozeti ve
  "Bu bir iddiadır; kulüplerden resmi açıklama yapılmadı" notu zorunlu; `iddia_kaynak` alanına kaynak yayınlar yazılır. Bedel etiketi "TEKLİF".
- Aşama çubuğu: 0 GÖRÜŞME · 1 ANLAŞMA · 2 İMZA · 3 RESMİ — iki kaynakta doğrulanan en ileri aşama işaretlenir, abartılmaz.
- FOTOĞRAF ZORUNLU: oyuncunun telifsiz (CC/kamu malı) fotoğrafı, atıf `foto_kaynak`ta. Ajans fotoğrafı yok. Bulunamazsa beklenir, Buğra'ya bildirilir.
- İki kulübün de arması yoksa paylaşılmaz (logosuz satır yok). Takım renkleri config/takim-renkleri.json'dan otomatik.
- Detay ızgarası en çok 4 hücre (Sözleşme, Açıklama tarihi, Forma, Önceki kulüp / Teklif, Durum…). Uydurma rakam yok.
- Resmî transfer, iddia olarak paylaşılmış bir haberi doğrularsa yeni RESMİ hikâye atılır (eskisi silinmez).

## SAYFAYI VERİMLİ KULLAN (Buğra, 21 Ara: "aşağıyı biraz daha kullanalım… tüm hikayelerde sayfayı verimli kullanalım")
- Telefonda mesaj çubuğu görselin altında kalıyor → hikâyelerde alt güvenli boşluk 140px (eskiden 270). Tüm hikâye türleri otomatik ~%9 büyür.
- Transfer İDDİA hikâyesinde "Bu bir iddiadır…" notu YOK; İDDİA rozeti yeterli.
- Alt satırda yalnız "Kaynak: …". Transfer hikâyesinde fotoğraf atfı fotoğrafın üstünde küçük satırda (CC BY gereği atıf görselde kalır).

## TRANSFER DOSYASI (Buğra, 21 Ara: "bu paylaşımın adı transfer dosyası olsun… piyasa değeri, takım geçmişi, sakatlık geçmişi gibi grafiksel bilgiler… pozisyonların sahada işaretlenmesi")
- İki sayfalık hikâye. Başlık bandında "TRANSFER DOSYASI" (`"kose"`), sağ üstte lig logolu etiket: `"tag":"İddia · Süper Lig","comps":["super-lig"]` (resmîde "Resmi · …").
- Sol üstteki sarı İDDİA rozeti YOK (`"rozet": false`).
- Sayfa 1 `transfer`: fotoğraf, ad, kulüpler, aşama, 4 bilgi hücresi. Sayfa 2 `transferDosya`: sahadaki yeri (mevkiler sahada), bonservis geçmişi grafiği, kariyer yolu (armalı), sakatlık zaman çizelgesi, alt şerit.
- Her veri iki kaynakla; doğrulanamayan bölüm (ör. çelişkili piyasa değeri) konmaz. Yayından önce Buğra onayı (ilk dosyalar için).
- TEK HİKÂYE (Buğra, 21 Ara: "tek hikayeye sığdır"): varsayılan tür `transferTek` — haber + profil tek sayfada (örnek: posts/2026-12-21/transfer-dosyasi-richarlison/tek.json). İki sayfalık `transfer` + `transferDosya` yalnız istenirse.
- Kariyer yolu (Buğra, 21 Ara): bonservis rakamı iki kulüp arasındaki geçiş çizgisinin üstünde; en sağda gideceği kulüp kesik çizgi + "?" ile. Sakatlık geçmişi konmaz. Mevki bölümü "MEVKİ" başlıklı, ortada.
- KİŞİSEL BİLGİ KARTI (Buğra, 21 Ara): sahanın (MEVKİ) yanında `"kunye"` kartı — doğum, doğum yeri, uyruk, boy, ayak, sözleşme (iki kaynakla doğrulanan alanlar).

## SES GETİREN İDDİALAR (Buğra, 24 Ara: "dedikodulardan da sükse uyandıranları paylaşabiliriz")
- Sıradan söylenti yine yok; ama gündemi sarsan iddialar (büyük 4 / milli takım yıldızı / dünyaca tanınan isim / rekor bedel) İDDİA hikâyesi olarak paylaşılır.
- Yine en az İKİ bağımsız güçlü kaynak (büyük gazete + kulübe yakın muhabir veya uluslararası güvenilir muhabir). Tek kaynaklı dedikodu yok, uydurma rakam yok.
- Tür `transfer`, `"durum":"iddia"`, aşama abartılmaz; fotoğraf telifsiz olmalı, yoksa paylaşılmaz.
