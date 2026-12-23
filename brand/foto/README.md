# Telifsiz fotoğraf havuzu (Buğra, 13 Ara 19:55: "telifsiz görsel havuzlarını kullanabilirsin")
Story ve kapak arka planlarında `"foto": "<dosya>"`, `"foto_kaynak": "Unsplash / <fotoğrafçı>"` ile kullanılır (pipeline/v4/hikaye.py foto()).
- Kaynaklar: Unsplash, Pexels, Pixabay (lisansları ticari kullanıma izin verir), Wikimedia Commons (CC0/CC BY — atıfla).
- Gerçek kişi/sporcu fotoğrafı yalnız serbest lisanslı ve atıflı olabilir; haber ajansı fotoğrafı ASLA.
- 15 Ara: upload.wikimedia.org ve commons.wikimedia.org erişilebilir ama sık 429 / "too busy" döner → `python3 pipeline/foto_al.py` (dürüst User-Agent, artan bekleme; tarayıcı taklidi YOK). `al` komutu dosyayı ve lisans .json'unu (foto_kaynak dahil) buraya yazar; CC0/CC BY/CC BY-SA/PD dışını reddeder.
- Commons araması meşgulse dosya adını bilerek `al` ile çek (stadyum, şehir, kupa, salon gibi mekân/nesne fotoğrafları kolay bulunur).

## Kullanım kuralları (Buğra, 15 Ara)
- Her post kapağında ve uygun hikâyede FOTOĞRAF denenir; bulunamazsa raporda söylenir. Doku/şablon yalnız son çare.
- Boğucu olmadan: Bülten lacivert ikili ton, Dev Ekran yalnız lacivert blokta, Perde Arkası eğik arşiv baskısı + soluk zemin (pipeline/v4/kapak.py foto_bg/baski).
- Dürüst altyazı: fotoğraf olayın kendisi değilse öyle sunulmaz (ör. bugünkü Parken fotoğrafı "PARKEN · KOPENHAG" — 2000 finali değil). Spec alanları: foto, foto_kaynak, foto_alt.
- Atıf kaynak satırına otomatik eklenir: "· Foto: <sahibi> / Wikimedia Commons, <lisans>".

## Her tür için (15 Ara)
- Postlar (tasarim.py): her sayfa türü `foto` + `foto_kaynak` alır → `foto_kat(p, ton)` katmanı + kaynak satırında atıf.
- Hikâyeler (hikaye.py): tüm türler `foto(s, ton)` katmanını destekler; arsiv sepya-yeşil, puan "tablo" tonunda.
- Kapaklar (kapak.py): `foto_bg` + Perde Arkası için `baski`.

- 429 İPUCU (23 Ara): upload.wikimedia.org 429 verirse `https://commons.wikimedia.org/w/thumb.php?f=<Dosya_adı>&w=3840` aynı görseli verir.
