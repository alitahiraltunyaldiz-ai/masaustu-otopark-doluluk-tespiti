# İlk doluluk tespiti denemesi

D02 düzenini normal ışıkta çektik. P2 ve P5'e kalem kapağı koyduk.
Boş referans fotoğrafıyla karşılaştırmada gri ton farkı 30'u aşan
pikselleri değişmiş saydık. Park alanının %20'sinden fazlası
değiştiğinde o alanı dolu olarak işaretledik.

| Park yeri | Değişen piksel oranı | Gerçek durum | Programın kararı |
|---|---:|---|---|
| P1 | %0,00 | Boş | Boş |
| P2 | %55,83 | Dolu | Dolu |
| P3 | %0,00 | Boş | Boş |
| P4 | %0,00 | Boş | Boş |
| P5 | %53,80 | Dolu | Dolu |
| P6 | %0,00 | Boş | Boş |

Program bu fotoğrafta 2 dolu ve 4 boş park yerini doğru belirledi.
