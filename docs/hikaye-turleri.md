# Hikâye türleri (örnekler: posts/onizleme-izgara/hikaye/spec.json, posts/2026-12-12/)
1. Maç sonu skoru — `story` + home/away/score + goller + tek cümle not. Örnek: posts/2026-12-12/mac-sonu-eyup-gs
2. Son dakika haber — `story` + logo_team + başlık + not kartı. Örnek: posts/2026-12-12/gundem-1607
3. İddia — tag "İddia" (`tag_sabit`), kicker "İddia · Transfer", info [Durum, Resmî açıklama yok]; iki güçlü kaynak şart.
4. İstatistik / seri — `story` + number + label (tek kelime birim) + tek cümle.
5. Maç günü — `story` + home/away (VS) + kicker "Bugün · saat · kanal" + tek cümle.
6. Arena Bülten yayında — duyuru; points = 3–4 öne çıkan sonuç/maç.
7. Özel gün — `type: ozel`, format story (gorevler/ozel-gun.md).

## puan (puan durumu hikâyesi) — 14 Ara
`{"type":"puan", tag, comps[], kicker, title "PUAN DURUMU", table:[{t,o,g,b,m,av,p,vurgu?}], zone:{ust:[..], alt:[..]}, source}`. Sıralı tablo; ust yeşil, alt kırmızı şerit; `vurgu: true` satırı açık yeşil. 18 takım tek sayfaya sığar. Veriler iki kaynakla (TFF + bir spor sitesi); logosu çıkmayan takımı raporda bildir.
