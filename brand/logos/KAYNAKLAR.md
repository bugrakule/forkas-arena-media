# Logo kaynakları (kütüphane)

| Klasör | İçerik | Kaynak | Lisans |
|---|---|---|---|
| lib/ | 25 Avrupa liginden 396 futbol kulübü | github.com/luukhopman/football-logos | repo |
| nba/ | 30 NBA takımı (takma adla: Lakers, Celtics…) | github.com/klunn91/team-logos | MIT |
| flags/ | 278 ülke bayrağı — milli takımlar (Türkiye, Türkiye (K), A Milli Takım…) | github.com/lipis/flag-icons | MIT |
| comp/ | Organizasyonlar: sampiyonlar-ligi, formula-1 (yıl yazısı kırpıldı), motogp, esl, fide | github.com/detain/svg-logos | — |
| f1/ | F1 takımları: ferrari, mclaren, haas, alpine, williams | github.com/detain/svg-logos | — |
| basket/ | 15 EuroLeague kulübü (Olympiacos, Panathinaikos, Partizan, Kızılyıldız, Žalgiris, Baskonia, Valencia, Monaco, Maccabi, Virtus, ALBA, ASVEL, Olimpia Milano, Darüşşafaka) | github.com/timurkulenovic/sports-logos | — |
| (otomatik) | Çok branşlı kulüpler: "Fenerbahçe Beko", "Galatasaray MCT Technic"… → kulübün ana arması (lib/) | — | — |
| (kök) | Elle eklenenler: <slug>.png/svg | kullanıcı / araştırma | — |

## Eklenenler (13 Ara 2026, Buğra: "ufc, olimpiyat gibi logoları unutma")
| comp/ dosyası | Kaynak | Lisans / not |
|---|---|---|
| ufc.svg (#D20A0A), fifa.svg (#326295) | github.com/simple-icons/simple-icons | CC0 (marka logoları sahiplerine aittir) |
| olimpiyat.svg, uefa-kupasi.svg (2000 dönemi UEFA Kupası logosu — tarihî hikâyelerde), uefa-super-kupa.svg, euroleague.svg, wimbledon.svg, roland-garros.svg | github.com/detain/svg-logos | — |
Bilerek ALINMAYANLAR: detain/svg-logos içindeki eski UFC (90'lar) ve eski ATP Tour logoları (güncel değil); "eczacibasi.svg" holding logosu (voleybol kulübü logosu değil).

## Eksik logo prosedürü (her görevde)
1. Render öncesi spec'teki her takım/kurum/organizasyon için logo var mı bak (render.py logo_uri).
2. Yoksa araştır: önce GitHub'da açık repo ara (WebSearch "github <takım/lig> logo png svg"), bulursan add_repo → sparse/shallow clone → doğru dosyayı brand/logos/ altına kopyala, bu tabloya satır ekle.
3. GitHub dışı sitelerden (logotyp.us, seeklogo, uefa.com, tff.org…) kabuk indiremez. O zaman önizlemede "Eksik logolar: …" satırıyla Buğra'ya kaynak linkini ver; dosya gelince ekle.
4. Logo bulunamazsa geçici olarak renkli kod rozeti kullanılır; logo asla elle çizilmez.

## Lig ve organizasyon logoları (comp/) — github.com/habereet/team-league-competition-logos
Avrupa Ligi, Uluslar Ligi, Trendyol Süper Lig, Premier League, La Liga, Serie A, Bundesliga, Ligue 1, Eredivisie, Liga Portugal, Championship, FA Cup, Carabao Cup, MLS, NBA, İskoçya/Belçika/Avusturya/Çekya/Norveç/Azerbaycan/Ukrayna/Slovakya ligleri. Sabah (Azerbaycan) arması: brand/logos/sabah.svg.
Kicker/comp'ta lig adı geçince logo başlık satırına otomatik gelir (render.py LEAGUE_LOGO + THEME).

## Taranan ve işe yaramayan kaynaklar (tekrar bakma)
Leo4815162342/football-logos (repoda sadece önizleme görselleri var; dosyalar football-logos.cc'de), klunn91 (yalnız ABD ligleri), frertommy (NBA/NFL/MLB + 7 Avrupa ligi kulübü — lib/ ile aynı).

## Hâlâ eksik (açık GitHub arşivlerinde yok; tarayıcı bağlanınca toplanacak)
Konferans Ligi, EuroLeague lig logosu, güncel ATP/WTA, voleybol kulüpleri (VakıfBank, Eczacıbaşı Dynavit, THY, Zeren, Ziraat Bankkart, Halkbank…), F1: Mercedes, Red Bull, Aston Martin, Sauber, Racing Bulls. Arşivdeki eski sürümler bilerek ALINMADI.

## Eklenenler (17 Ara 2026, Buğra: "logosuz görselsiz istemiyorum")
| basket/ dosyası | Kaynak |
|---|---|
| turk-telekom.png | upload.wikimedia.org/wikipedia/en/c/cb/Türk_Telekom_Basketbol_logo.png |
| tofas.png | upload.wikimedia.org/wikipedia/en/9/9d/Tofaş_SK_logo.png |
| reyer-venezia.png | upload.wikimedia.org/wikipedia/en/d/d1/Reyer_Venezia_logo.png |
| buducnost.png | github.com/timurkulenovic/sports-logos (KK_Buducnost) |
Wikipedia logoları (en) adil kullanım kapsamındaki gerçek kulüp logolarıdır; dosya adı md5 yoluyla doğrulanır, elle çizilmez.
EKSİK (voleybol): VakıfBank SK, Eczacıbaşı SK, UNI Opole, Savino Del Bene Scandicci (en/f/f0/Pallavolo_Scandicci_logo.png — 429, tekrar dene), CEV Şampiyonlar Ligi (commons: CEV_Champions_League_2021_Logo.png, lisans kontrol edilecek).

## HD armalar (19 Ara 2026, Buğra: "her görsel olabildiği kadar kaliteli olmalı")
| Klasör | İçerik | Kaynak |
|---|---|---|
| hd/ | 179 futbol kulübü, 700x700 şeffaf PNG (lib/ ile aynı dosya adı; logo_uri önce hd/'ye bakar) | football-logos.cc (assets.football-logos.cc) — `pipeline/logo_hd.py` |
Eşleşmeler: TABLO (elle doğrulanmış) + `oto` (ek kelimeler atıldıktan sonra birebir aynı ad). 19 Ara'da hepsi eski armayla yan yana gözle kontrol edildi.

## NFL (comp/nfl.svg) — 23 Ara
github.com/babel/website · website/static/img/users/nfl.svg (resmî NFL kalkanı).
