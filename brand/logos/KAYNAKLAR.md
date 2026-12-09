# Logo kaynakları (kütüphane)

| Klasör | İçerik | Kaynak | Lisans |
|---|---|---|---|
| lib/ | 25 Avrupa liginden 396 futbol kulübü | github.com/luukhopman/football-logos | repo |
| nba/ | 30 NBA takımı (takma adla: Lakers, Celtics…) | github.com/klunn91/team-logos | MIT |
| flags/ | 278 ülke bayrağı — milli takımlar (Türkiye, Türkiye (K), A Milli Takım…) | github.com/lipis/flag-icons | MIT |
| comp/ | Organizasyonlar: sampiyonlar-ligi, formula-1 (yıl yazısı kırpıldı), motogp, esl, fide | github.com/detain/svg-logos | — |
| f1/ | F1 takımları: ferrari, mclaren, haas, alpine, williams | github.com/detain/svg-logos | — |
| (otomatik) | Çok branşlı kulüpler: "Fenerbahçe Beko", "Galatasaray MCT Technic"… → kulübün ana arması (lib/) | — | — |
| (kök) | Elle eklenenler: <slug>.png/svg | kullanıcı / araştırma | — |

## Eksik logo prosedürü (her görevde)
1. Render öncesi spec'teki her takım/kurum/organizasyon için logo var mı bak (render.py logo_uri).
2. Yoksa araştır: önce GitHub'da açık repo ara (WebSearch "github <takım/lig> logo png svg"), bulursan add_repo → sparse/shallow clone → doğru dosyayı brand/logos/ altına kopyala, bu tabloya satır ekle.
3. GitHub dışı sitelerden (logotyp.us, seeklogo, uefa.com, tff.org…) kabuk indiremez. O zaman önizlemede "Eksik logolar: …" satırıyla Buğra'ya kaynak linkini ver; dosya gelince ekle.
4. Logo bulunamazsa geçici olarak renkli kod rozeti kullanılır; logo asla elle çizilmez.

## Hâlâ eksik (açık GitHub arşivlerinde güncel sürümü yok; tarayıcı bağlanınca toplanacak)
Avrupa Ligi, Konferans Ligi, Trendyol Süper Lig, güncel EuroLeague, güncel ATP/WTA, Anadolu Efes, VakıfBank, Eczacıbaşı Dynavit, Mercedes/Red Bull/Aston Martin/Sauber/Racing Bulls (F1). Arşivdeki eski sürümler (2016 öncesi EuroLeague, eski ATP, eski Mercedes) bilerek ALINMADI.
