# Masaüstü Otopark Doluluk Tespiti

KTO Karatay Üniversitesi Dijital Görüntü İşleme dersi, 8. proje konusu.

Bu proje, kâğıt üzerine çizilmiş altı park yerini fotoğraftan tespit eder. Kalemtıraşlar park eden araçları temsil eder. Program her yeri boş veya dolu olarak işaretler, toplam boş yer sayısını verir ve arka plan farkı ile Canny kenar farkının sonuçlarını ayrı ayrı gösterir.

## Ekip

| Ad soyad | GitHub kullanıcı adı | Projedeki katkı | Pay |
|---|---|---|---:|
| İzzet Nezih Yazar | `YZR7q` | Fotoğraf çekimine katıldı. Park kutularını otomatik seçen, perspektifi düzelten ve arka plan farkı ile Canny yöntemleriyle doluluğu hesaplayan kodu geliştirdi. Test sonuçlarını Ali Tahir ile birlikte değerlendirdi.Testlerde tespit edilen hatalara yönelik kodda düzenlemeler yaptı ve değişiklikleri yeniden test etti. | %50 |
| Ali Tahir Altunyaldız | `alitahiraltunyaldiz-ai` | Otopark düzeneğini ve doluluk senaryolarını hazırladı. Fotoğrafları çekip her park yerini boş veya dolu olarak etiketledi. Yazılımın testine katıldı. Arka plan farkı ve Canny yöntemlerinin P1–P6 için verdiği kararları gerçek etiketlerle karşılaştırıp hatalı tespitleri İzzet ile birlikte inceledi. | %50 |

## Yöntem

1. **Park alanını bulma.** Görüntü gri tona çevrilir, uyarlamalı eşikleme ve morfolojik kapama uygulanır. Dış konturdan park alanının dört köşesi bulunur.
2. **Perspektif düzeltme.** Dört köşe 600 × 400 piksellik dikdörtgene eşlenir. Alan iki satıra ve üç sütuna ayrılarak P1–P6 otomatik seçilir.
3. **Arka plan farkı.** Fotoğraf boş referansla karşılaştırılır. Kutudaki genel parlaklık kaymasının etkisini azaltmak için farkın medyanı çıkarılır. Parlaklık farkı 25’i aşan pikseller kutu içinin en az %10’unu oluşturuyorsa kutu dolu sayılır.
4. **Canny kenar farkı.** Fotoğrafın ve boş referansın kenar haritaları karşılaştırılır. Kutu kenarından 7 piksel içeride kalan bölgede kenar farkı oranı en az %0,30 ise kutu dolu sayılır.

## Kurulum

Python ve bir terminal gerekir. Projeyi yeni kurarken aşağıdaki komutu repo ana dizininden çalıştırın. Gerekli paket sürümleri [requirements.txt](requirements.txt) dosyasında tanımlıdır.

```bat
python -m pip install -r requirements.txt
```

Örnek çalıştırmalar Python 3.14.6, `opencv-python` 5.1.0.95 ve NumPy 2.4.6 ile doğrulandı.

## Çalıştırma

Kaynak kod ve önemli fonksiyon açıklamaları [src/otopark.py](src/otopark.py) dosyasındadır. İşlenecek fotoğrafı ve boş otopark referansını `data/` klasörüne koyun. Komutları repo ana dizininden çalıştırın.

### Fotoğraf adını kodda seçme

`otopark.py` dosyasının başında işlemek istediğiniz fotoğrafı `DEFAULT_PHOTO` satırına yazın.

```python
DEFAULT_PHOTO = "test_6.jpg"
DEFAULT_REFERENCE = "D01_normal"
```

Fotoğraf adını komuta eklemeden çalıştırın. Program `DEFAULT_PHOTO` ile seçilen görüntüyü `data/` altında arar.

```bat
python src/otopark.py --no-show
```

`DEFAULT_REFERENCE` boş otopark fotoğrafının adıdır. Kod `test_6.jpg` gibi özel adlarda bu ayarı kullanır. Fotoğraf adı `_normal`, `_golge` veya `_deg` ile bitiyorsa çekim türüne uygun referansı otomatik seçer.

### Fotoğraf adını komutta seçme

Tek çalıştırma için bir fotoğraf seçmek isterseniz repo ana dizininden dosya yolunu komutta verin. Program o çalıştırmada komuttaki fotoğrafı işler.

```bat
python src/otopark.py data/test_1.jpg --no-show
python src/otopark.py data/D12_deg.jpg --no-show
```

- `--no-show` görselleri kaydedip terminale döner. Bu seçenek kaldırıldığında sonuçlar pencerelerde açılır.
- `--sadece-kutular` yalnızca otomatik bulunan park kutularını çizer.

## Veri ve etiketler

Telefonla çekilen orijinal fotoğraflar ve `duzenler.csv` etiketi teslimde `data/` altında yer alır. `P1`–`P6` sütunlarında `0` boş, `1` dolu anlamına gelir. `kume` sütunu geliştirme ve bağımsız test ayrımını gösterir.

| Görüntüler | Çekim koşulu | Adet |
|---|---|---:|
| D01–D14 | Normal üstten, gölgeli üstten ve yaklaşık 45° | 42 |
| D15–D18 | Park çizgisini taşan nesne, üstten ve yaklaşık 45° | 8 |
| `test_1`–`test_6` | Yeni doluluk düzenleri, normal üstten | 6 |

Mevcut veri içinde ana plana ait 48 fotoğraf ve ileri hedefe ait 8 çizgi taşması fotoğrafı bulunuyor. 60 fotoğraflık ana planı tamamlamak için altı test düzeninin gölgeli ve açılı çekimleri eklenmeli.

## Örnek çıktı

`test_1.jpg` çalıştırıldığında iki yöntem de **P5 dolu, diğer beş park yeri boş** sonucunu verdi.

| Üretilen dosya | İçeriği |
|---|---|
| `otopark_test_1_kutular.png` | Orijinal fotoğraf üzerinde otomatik seçilen altı park yeri |
| `otopark_test_1_arka_plan.png` | Arka plan farkıyla elde edilen doluluk kararı |
| `otopark_test_1_canny.png` | Canny kenar farkıyla elde edilen doluluk kararı |

Program PNG dosyalarını repo ana dizinindeki `results/` klasörüne yazar. Klasör ilk çalıştırmada oluşturulur.

## Test sonuçları

Mevcut altı bağımsız üstten çekimde iki yöntem de **36/36 park yeri etiketini** doğru buldu. P1–P6’nın her biri için F1 **1,00**, boş yer sayısının ortalama mutlak hatası (MAE) **0,00** çıktı.

Sekiz çizgi taşması fotoğrafında boş yer sayısının MAE’si arka plan farkında **2,25**, Canny’de **0,50** oldu. Ölçüm tabloları, çekim koşulları ve D17–D18 hata analizi [Rapor.md](Rapor.md) dosyasındadır.

## Bilinen sınırlamalar

- Program dik konumda görünen 2 × 3 ızgaraya göre çalışır. Dış köşelerin kadraj dışında kalması veya zayıf görünmesi kutu tespitini bozabilir.
- Yanlış boş referans, sert gölge veya kaymış çizgiler hatalı doluluk kararına yol açabilir.
- Park çizgisini geçen nesne, temas ettiği kutularda kullanılan eşiği aşarsa birden fazla yeri dolu gösterebilir. İnce taşmalar ölçüm eşiklerinin altında kalabilir.
