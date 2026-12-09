# Logo kaynakları (kütüphane)

| Klasör | İçerik | Kaynak | Lisans |
|---|---|---|---|
| lib/ | 25 Avrupa liginden 396 futbol kulübü | github.com/luukhopman/football-logos | repo |
| nba/ | 30 NBA takımı (takma adla: Lakers, Celtics…) | github.com/klunn91/team-logos | MIT |
| flags/ | 278 ülke bayrağı — milli takımlar (Türkiye, Türkiye (K), A Milli Takım…) | github.com/lipis/flag-icons | MIT |
| comp/ | Organizasyon logoları (sampiyonlar-ligi; diğerleri bekliyor) | detain/svg-logos + kullanıcı | — |
| (kök) | Elle eklenenler: <slug>.png/svg | kullanıcı / araştırma | — |

## Eksik logo prosedürü (her görevde)
1. Render öncesi spec'teki her takım/kurum/organizasyon için logo var mı bak (render.py logo_uri).
2. Yoksa araştır: önce GitHub'da açık repo ara (WebSearch "github <takım/lig> logo png svg"), bulursan add_repo → sparse/shallow clone → doğru dosyayı brand/logos/ altına kopyala, bu tabloya satır ekle.
3. GitHub dışı sitelerden (logotyp.us, seeklogo, uefa.com, tff.org…) kabuk indiremez. O zaman önizlemede "Eksik logolar: …" satırıyla Buğra'ya kaynak linkini ver; dosya gelince ekle.
4. Logo bulunamazsa geçici olarak renkli kod rozeti kullanılır; logo asla elle çizilmez.
