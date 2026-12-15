# Masaüstü Otopark Doluluk Tespiti

**KTO Karatay Üniversitesi · Dijital Görüntü İşleme · 8. Proje**

| Ekip üyesi | GitHub |
|---|---|
| İzzet Nezih Yazar | `YZR7q` |
| Ali Tahir Altunyaldız | `alitahiraltunyaldiz-ai` |

## 1. Problem ve amaç

Bu çalışmada kâğıda çizilen altı park yerinden hangilerinin boş ve hangilerinin dolu olduğunu bir fotoğraftan belirledik. Park eden araçları kalemtıraş ve benzeri küçük nesnelerle temsil ettik. Program ızgarayı otomatik buluyor, her park yerine P1–P6 arasında bir numara veriyor ve toplam boş yer sayısını hesaplıyor.

Temel deneyde kamera üstten bakıyor. Açı ve ışık değişimlerinin etkisini incelemek için gölgeli ve yaklaşık 45° çekimler de kullandık. Aynı fotoğraflarda **arka plan farkı** ile **Canny kenar farkını** karşılaştırdık. İleri hedefte, bir nesne komşu park yerine taştığında iki yöntemin nasıl karar verdiğini inceledik.

## 2. Veri seti ve deney planı

| Grup | Düzen ve çekim koşulları | Fotoğraf sayısı |
|---|---|---:|
| Geliştirme | D01–D14. Her düzen normal üstten, gölgeli üstten ve yaklaşık 45° açıyla çekildi. | 42 |
| Çizgi taşması deneyi | D15–D18. Dört düzenin her biri üstten ve açılı çekildi. | 8 |
| Bağımsız test | `test_1`–`test_6`. Altı yeni doluluk düzeni normal ışıkta üstten çekildi. | 6 |

`duzenler.csv` dosyasında her düzen için P1–P6 etiketleri bulunur. **0** boş, **1** dolu anlamına gelir. Çizgi taşması deneyinde nesnenin bir kısmı bir park yerine giriyorsa o yer de dolu olarak etiketlendi. Böylece tek nesne birden fazla kutuyu dolu yapabilir.

Boş otoparkın üç çekimi `D01_normal.jpg`, `D01_golge.jpg` ve `D01_deg.jpg` olarak kaydedildi. `find_reference()` çekim türüne uygun boş görüntüyü seçer. `test_1` gibi özel adlarda kod `DEFAULT_REFERENCE` değerini kullanır. Test aşamasında daha önce belirlenen eşikleri sabit tuttuk. D15–D18 taşma çekimleri yöntem geliştirme sırasında incelendiği için bu karelerin sonuçlarını ayrı değerlendirdik.

Föydeki 60 ana fotoğraflık planın 48 fotoğrafı bu ölçüme dahil edildi. Altı test düzeninin gölgeli ve açılı çekimleri tamamlandığında bağımsız test seti 18 fotoğrafa çıkacak. Sekiz taşma fotoğrafı ileri hedef deneyine ait.

## 3. Görüntü işleme yöntemleri ve kodun önemli noktaları

### 3.1. Izgaranın dış sınırını bulma

`rectify_grid()` görüntüyü önce en fazla 900 piksel genişliğe ölçekler ve gri tona dönüştürür. **Uyarlamalı Gauss eşikleme**, her pikseli çevresindeki parlaklığa göre değerlendirir. Böylece ızgaranın koyu çizgileri farklı aydınlatma koşullarında maskede öne çıkar. **3 × 3 morfolojik kapama**, çizgilerdeki küçük kopuklukları birleştirmeye yardımcı olur.

`cv2.findContours()` maskenin dış konturlarını çıkarır. Kod adayları alanlarına göre inceler, küçük bölgeleri eler ve `cv2.convexHull()` ile sınırı dışbükey hale getirir. `cv2.approxPolyDP()` konturu sadeleştirir. Dört köşeli aday, park alanının dış sınırı olarak alınır. Bu adım, kutu koordinatlarını elle girmek yerine görüntüdeki ızgaranın konumunu kullanmamızı sağlar.

### 3.2. Perspektif düzeltme ve otomatik kutu seçimi

Açılı fotoğrafta dikdörtgen park alanı yamuk gibi görünür ve kutular görüntüde farklı boyutlara sahip olur. Kod dört köşeyi **sol üst, sağ üst, sağ alt, sol alt** sırasına dizer. `cv2.getPerspectiveTransform()` bu köşeleri 600 × 400 piksellik hedef dikdörtgenin köşelerine eşleyen dönüşüm matrisini hesaplar. `cv2.warpPerspective()` bu matrisi uygulayarak üstten görünüme yakın bir görüntü üretir.

Düzeltilen alan **üç sütun ve iki satıra** bölünür. Her kutu 200 × 200 pikseldir. Üst sıra P1–P3, alt sıra P4–P6 olur. Güncel fotoğraf ve boş referans ayrı ayrı düzeltildiği için aynı konumdaki park yerleri aynı koordinatlar üzerinden karşılaştırılabilir.

`draw_selected_cells()` ters dönüşüm matrisini kullanarak kutu köşelerini açılı görüntüye geri taşır. `cv2.perspectiveTransform()` poligonların konumunu hesaplar ve `cv2.polylines()` bu sınırları görüntü üzerine çizer. Bu çıktıdan ızgaranın doğru seçilip seçilmediği kontrol edilebilir.

### 3.3. Arka plan farkı

Arka plan yönteminde bir kutuda boş referansa göre **kaç pikselin parlaklığının belirgin biçimde değiştiği** ölçülür. `analyze()`, iki gri görüntüyü `int16` türüne çevirip çıkarır. İşaretli tür kullanımı, güncel görüntü referanstan daha koyu olduğunda oluşan negatif farkı korur.

```python
difference = gray.astype(np.int16) - reference_gray.astype(np.int16)
region = difference[interior]
corrected = np.abs(region - np.median(region))
background_ratio = float((corrected > 25).mean())
```

Kutunun kenarındaki 10 piksel ölçümden çıkarılır. Medyanı çıkarmak kutudaki genel parlaklık kaymasının etkisini azaltır. Kalan mutlak farkı **25’i aşan piksellerin oranı en az %10** ise kutu dolu sayılır. Nesne kutunun yeterli bir alanını kapladığında yöntem güçlü bir sinyal verir. Yalnızca küçük bir parçanın komşu kutuya girmesi durumunda oran eşik altında kalabilir.

### 3.4. Canny kenar farkı

Canny yöntemi nesnenin gövde sınırı ve bıçak çevresi gibi **parlaklığın hızlı değiştiği bölgeleri** kullanır. `canny_edges()` önce 5 × 5 Gauss filtresiyle küçük gürültüyü azaltır, sonra Canny’nin düşük ve yüksek eşiklerini **50 ve 150** olarak uygular. `cv2.absdiff()` güncel fotoğrafın kenar haritasıyla boş referansın kenar haritasını karşılaştırır.

```python
edge_difference = cv2.absdiff(canny_edges(gray), canny_edges(reference_gray))
edge_ratio = float((edge_region != 0).mean())
occupied_canny = edge_ratio >= CANNY_THRESHOLD
```

Kutu sınırından 7 piksel içeride ölçüm yapılır. Kenar farkı olan piksellerin oranı **%0,30 veya üzerindeyse** kutu dolu kabul edilir. 50 ve 150 değerleri kenar haritasını çıkarmak için, %0,30 ise park yerinin dolu olup olmadığına karar vermek için kullanılır. Kalemtıraşın küçük bir bölümü dahi belirgin kenar içerdiğinde yöntem taşmayı yakalayabilir.

### 3.5. Programın girişi ve çıktıları

| Kod bölümü | Görevi |
|---|---|
| `DEFAULT_PHOTO`, `find_photo()` | Fotoğrafı kodda belirtilen addan veya komut satırında verilen yoldan bulur. |
| `find_reference()` | Çekim türüne uygun boş otopark görüntüsünü seçer. |
| `rectify_grid()`, `draw_selected_cells()` | Izgarayı hizalar, P1–P6 kutularını oluşturur ve çizimlerini üretir. |
| `analyze()` | Her kutu için arka plan ve Canny kenar farkı oranlarını hesaplar. |
| `occupancy_outputs()` | Eşikleri uygular, dolu kutuları kırmızı ve boş kutuları yeşil olarak gösterir. Toplam boş yer sayısını yazar. |

Bir çalıştırmada otomatik seçilen kutular, arka plan sonucu ve Canny sonucu olmak üzere üç PNG üretilebilir. `--no-show` kullanıldığında program bu dosyaları pencereleri açmadan kaydeder.

## 4. Karşılaştırmalı deney ve sayısal sonuçlar

Her fotoğrafta iki yöntem aynı girdi, aynı hizalama ve aynı gerçek etiketlerle değerlendirildi. **Dolu** pozitif sınıf olarak alındı. Her park yeri için F1 skoru `2 × TP / (2 × TP + FP + FN)` ile hesaplandı. **MAE**, fotoğraf başına tahmin edilen boş yer sayısıyla gerçek boş yer sayısı arasındaki mutlak farkın ortalamasıdır.

### Bağımsız test

| Yöntem | P1 F1 | P2 F1 | P3 F1 | P4 F1 | P5 F1 | P6 F1 | Doğru kutu | Boş yer MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arka plan farkı | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 36/36 | 0,00 |
| Canny kenar farkı | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 36/36 | 0,00 |

| Test fotoğrafı | Gerçek dolu yerler | Gerçek boş sayısı | Arka plan boş sayısı | Canny boş sayısı |
|---|---|---:|---:|---:|
| `test_1.jpg` | P5 | 5 | 5 | 5 |
| `test_2.jpg` | P1, P6 | 4 | 4 | 4 |
| `test_3.jpg` | P1, P3, P5 | 3 | 3 | 3 |
| `test_4.jpg` | P1, P2, P3, P4, P6 | 1 | 1 | 1 |
| `test_5.jpg` | P2, P3, P4, P5 | 2 | 2 | 2 |
| `test_6.jpg` | P2, P4, P6 | 3 | 3 | 3 |

Her iki yöntem de bu altı üstten çekimde aynı sonucu verdi. Bağımsız test tablosu yalnızca normal ışıkta üstten çekimleri kapsıyor.

### Gölge, açı ve çizgi taşması deneyleri

D01–D14 geliştirme görüntülerinde iki yöntem de normal, gölgeli ve açılı koşulların her birinde **84/84** kutu etiketini doğru buldu. Bu ölçüme üç boş D01 referansının kendiyle karşılaştırılması da dahil.

| Çizgi taşması koşulu | Fotoğraf | Arka plan doğru kutu | Canny doğru kutu | Arka plan MAE | Canny MAE |
|---|---:|---:|---:|---:|---:|
| Üstten | 4 | 14/24 | 22/24 | 2,50 | 0,50 |
| Açılı | 4 | 16/24 | 22/24 | 2,00 | 0,50 |
| Birlikte | 8 | 30/48 | 44/48 | 2,25 | 0,50 |

## 5. Hata analizi ve sonuç

**D18 açılı çekiminde** mavi kalemtıraş P2’den P5’e taşıyordu. P5’te arka plan farkı **%5,43** kaldı ve %10 eşiğini geçemedi. Canny kenar farkı ise **%0,33** ile %0,30 eşiğini geçti. Gerçek dolu yerler P1, P2 ve P5 idi. Arka plan yöntemi P1 ve P2’yi, Canny üç kutuyu da dolu buldu. Sonuç görselleri `otopark_D18_degedge_arka_plan.png` ve `otopark_D18_degedge_canny.png` olarak kaydedilebilir.

**D17 açılı çekiminde** Canny, kalemtıraşın temas ettiği P2 ve P5’i kaçırdı. Bu kutularda kenar farkı yaklaşık **%0,22** kaldı. Bu örnek, nesnenin çizgiyi geçmesinin her kutuda eşik üstünde ölçüm üretmeye yetmediğini gösteriyor.

Mevcut testte normal üstten çekimler her iki yöntemle başarılıydı. Taşan nesne deneyinde Canny daha az boş yer sayım hatası yaptı. Sonuçlar bu maketin sabit 2 × 3 düzenine, görünür dış köşelerine ve aynı düzenin boş referansına dayanır. Yeni gölgeli ve açılı test çekimleriyle iki yöntemin bu koşullardaki performansı ayrıca ölçülebilir.

## 6. Ekip katkıları

| Ekip üyesi | Katkı | Pay |
|---|---|---:|
| İzzet Nezih Yazar | Fotoğraf çekimlerine katıldı. Otomatik kutu seçimi, perspektif düzeltme, arka plan farkı ve Canny yöntemlerinin kodunu geliştirdi. İki yöntemi test fotoğraflarında çalıştırdı ve sonuçları Ali Tahir ile birlikte değerlendirdi. | %50 |
| Ali Tahir Altunyaldız | Otopark düzeneğini ve doluluk senaryolarını hazırladı. Fotoğraf çekimlerine katıldı, görüntüleri düzenledi ve  boş/dolu etiketlerini oluşturdu. Test aşamasında program çıktılarını gerçek etiketlerle İzzet ile birlikte karşılaştırdı. | %50 |

## Ders yönergesi

Bu rapor, Dijital Görüntü İşleme Dönem Projesi Yönergesi’nin 3. sayfasındaki rapor kapsamına, 5. sayfasındaki masaüstü otopark hedefi ve ölçütlerine, 7. sayfasındaki veri toplama planına göre hazırlanmıştır.
