# Yapay Zekâ Kullanım Kaydı

Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.

## Oturum 1 — 01.12.2026

### Oturum bilgileri

- **Kullanılan araç:** ChatGPT (Codex çalışma modu). 
- **Çalışmanın amacı:** Park yerlerini otomatik seçmek ve açılı çekimde doluluğu hesaplamak.
- **İlgili uygulama commit’i veya pull request:** 

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Başlangıç kodunun incelenmesi | Kavram açıklama | `test1.py`, `cv2.selectROI()` | Öğrencinin mevcut kodu incelendi. Park sırasındaki uyuşmazlık ve elle seçim adımı açıklandı. |
| Dört köşenin bulunması ve perspektif düzeltme | Yöntem önerisi, kod üretimi | `test2.py`, `rectify_grid()` | Önerildi, kodu yazıldı, dosyaya uygulandı ve fotoğraflarla test edildi. |
| Açılı görüntüde kutuların gösterilmesi | Kod üretimi, test hazırlama | `draw_selected_cells()`, `--sadece-kutular` | Ters dönüşümle kutular çizildi. Seçim modu boş referans bulunmayan örnek bir klasörde çalıştırıldı. |

### Yöntem ve ders kapsamına uygunluk

- Uyarlamalı eşikleme, morfolojik kapama ve kontur analizi, kâğıttaki dış çizgileri bulmak için kullanıldı. Dört köşe 600 × 400 piksellik düzleme eşlendi. P1–P6, üstten başlayarak satır sırasıyla çıkarıldı.
- Doluluk kararında arka plan farkı ve Canny kenar farkı kullanıldı. İşlem zinciri klasik OpenCV işlemleri ve geometriye dayanıyordu.

### Literatür taramasına yapay zekâ katkısı

Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar

- Yapay zekâ yerel klasördeki 42 geliştirme fotoğrafını çalıştırdı. Otomatik kutu seçimi doğrulandı. D12’nin açılı çekiminde P1, P4 ve P5 dolu çıktı.
- Perspektif düzeltmesinden sonra eski %3 Canny doluluk eşiği dolu kutuları kaçırdı. Geliştirme görüntülerinde %1 eşiğiyle yeniden kontrol yapıldı. Bağımsız test performansı bu oturumda doğrulanmadı.


## Oturum 2 — 02.12.2026

### Oturum bilgileri

- **Kullanılan araç:** ChatGPT (Codex çalışma modu). Model sürümü öğrenci tarafından doldurulacak.
- **Çalışmanın amacı:** Projede kullanılan yöntemlerin literatür dayanaklarını incelemek ve kaynakları raporlamak.

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Otopark ve görüntü işleme kaynaklarının aranması | Literatür desteği | `Literatur.md` | Canny, arka plan güncelleme, uyarlamalı eşikleme, PKLot ve perspektif dönüşümü için kaynak arandı. |
| Kaynakların yöntem ve sınırlılıklarının özetlenmesi | Literatür desteği, dokümantasyon | `Literatur.md` | Dört akademik çalışma ve bir teknik belge dosyaya eklendi. Projeyle bağlantıları ayrı ayrı yazıldı. |

### Yöntem ve ders kapsamına uygunluk

- Kaynak seçimi klasik kenar tespiti, aydınlatma değişimi ve dört noktalı perspektif dönüşümü üzerine yapıldı.
- PKLot, veri tasarımı ve yeni düzenlerle değerlendirme örneği olarak kullanıldı. Makaledeki öğrenilen sınıflandırıcılar projeye uygulanmadı.

### Literatür taramasına yapay zekâ katkısı

| Kaynak veya arama konusu | Yapay zekânın yaptığı işlem | Erişim ve doğrulama durumu | Literatur.md dosyasına katkı |
|---|---|---|---|
| Canny, kenar tespiti | Yöntemin amacı ve sınırlılıkları özetlendi. | Özet ve yöntem girişi okundu. Yazar, yıl ve DOI doğrulandı. | Dosyaya eklendi. |
| Wallflower, arka plan güncelleme | Kurumsal yayın özeti incelendi. | Özet okundu. Yazarlar, yıl ve DOI doğrulandı. Tam metin doğrulanmadı. | Dosyaya eklendi. |
| Bradley ve Roth, uyarlamalı eşikleme | Yerel eşikleme ve gölgeli örnekler incelendi. | Tam metinden özet, deney ve tartışma bölümleri okundu. DOI doğrulandı. | Dosyaya eklendi. |
| PKLot, otopark veri seti | Çekim çeşitliliği ve yeni otoparklarda test sonuçları özetlendi. | Tam metinden özet ve sonuç bölümleri okundu. Yazar sırası ve DOI doğrulandı. | Dosyaya eklendi. |
| OpenCV, geometrik dönüşümler | Dört noktadan perspektif matrisi hesaplayan işlevin açıklaması incelendi. | İlgili teknik belge bölümü okundu ve bağlantı doğrulandı. | Dosyaya eklendi. |

### Doğrulama ve açık sorunlar

- Dosyadaki kaynak sayısı ve dört DOI kontrol edildi. Bu oturumda yeni görüntü testi çalıştırılmadı. Kaynakları öğrencilerin bizzat okuyup doğruladığına ilişkin bilgi bulunmuyor.



## Oturum 3 — 07.12.2026

### Oturum bilgileri

- **Kullanılan araç:** ChatGPT (Codex çalışma modu). Model sürümü öğrenci tarafından doldurulacak.
- **Çalışmanın amacı:** Dosya adı hatasını gidermek ve taşan nesnelerin doluluk kararını incelemek.


### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Taşma fotoğraflarının açılması | Hata ayıklama, kod üretimi | `test2.py`, `find_reference()` | Öğrencinin terminal hatası incelendi. `_edge` ve `_degedge` adları için eşleşmeler uygulandı ve D18’in iki çekimiyle test edildi. |
| Canny karar eşiğinin ayarlanması | Test hazırlama, kod üretimi | `CANNY_THRESHOLD`, `CANNY_MARGIN` | Birkaç ayar denendi. %0,30 eşik ve 7 piksel pay dosyaya uygulandı ve yeniden test edildi. |
| Taşma kuralının netleştirilmesi | Sonuç yorumlama | D18, P2 ve P5 | Öğrenci, nesnenin girdiği her kutunun dolu sayılmasını istedi. Sonuç bu kurala göre değerlendirildi. |

### Yöntem ve ders kapsamına uygunluk

- Canny haritasındaki değişen kenar pikselleri sayıldı. Kutu sınırına çok yakın pikseller, kâğıda çizilen çizginin etkisini azaltmak için ölçümün dışında tutuldu.
- Canny karar eşiği, kenar haritasının üretilmesinde kullanılan 50 ve 150 eşiklerinden ayrı ayarlandı.

### Literatür taramasına yapay zekâ katkısı

Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar

- Yapay zekânın ara denemesinde **D02_golge.jpg** içindeki **P6 gerçekte boştu**, ancak 5 piksel kenar payı ve %0,75 eşikle %1,723 kenar farkı ölçülerek yanlışlıkla dolu sayıldı. Bu ayar kullanılmadı. Uygulanan 7 piksel ve %0,30 ayarında P6 boş çıktı.
- D18’in iki fotoğrafında güncel Canny ayarı P1, P2 ve P5’i dolu buldu. Öğrencinin paylaştığı sonuç ekranında açılı D18 için Canny P5’i dolu, arka plan farkı boş gösterdi. Bu taşma çekimleri eşik ayarında kullanıldığı için bağımsız test değerlendirmesi bu oturumda doğrulanmadı.



## Oturum 4 — 11.12.2026

### Oturum bilgileri


- **Kullanılan araç:** ChatGPT (Codex çalışma modu). 
- **Çalışmanın amacı:** Bağımsız test düzenlerini belirlemek, etiketleri hazırlamak ve fotoğraf adı kullanımını kolaylaştırmak.


### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Altı test düzeni için yerleşim şeması | Test hazırlama, dokümantasyon | `Test_Park_Duzenleri.png` | Görsel, etiket tablosuna göre oluşturuldu. Kutuların konumları çizimden kontrol edildi. |
| Fotoğrafların etiketlenmesi | Test hazırlama | `duzenler.csv` | Öğrencinin sağladığı test görüntüleri görsel olarak kontrol edildi. D18’den sonra `test_1`–`test_6` satırları `test` olarak eklendi. |
| Serbest fotoğraf adları | Hata ayıklama, kod üretimi | `test4.py`, `DEFAULT_PHOTO` | Öğrencinin istediği adlandırma uygulandı. Altı dosya uzantı yazılmadan başarıyla açıldı. |
| Projeyi çalıştırma açıklaması | Dokümantasyon | `README.md` | Kurulum, veri, yöntem, örnek çıktı ve sınırlamalar yazıldı. Örnek komutların çalışması kontrol edildi. |

### Yöntem ve ders kapsamına uygunluk

- Test etiketleri programın tahmininden alınmadı. Fotoğraflarda hangi kutuda nesne bulunduğuna bakılarak oluşturuldu.
- Özel fotoğraf adlarında boş referans için `DEFAULT_REFERENCE` kullanıldı. Çekim türü eki bulunan adlar, o koşula uygun boş fotoğrafı seçmeye devam etti.

### Literatür taramasına yapay zekâ katkısı

Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar

- Yapay zekâ altı test fotoğrafının dizilimlerini kontrol etti. D15 taşma görüntüsünde boş görünen P5’in etiketi de düzeltildi. D19 ve D20 taslak satırlarının karşılığı, dosya adlarına uygun biçimde test tablosunda yer aldı.
- Varsayılan çağrı ve altı uzantısız dosya adı Anaconda ortamında çalıştırıldı. Başka bir örnekte boşluk içeren WebP dosya adı denendi. Altı test düzeninin 12 gölgeli ve açılı çekiminin tamamlanması bu oturumda doğrulanmadı.



## Oturum 5 — 16.12.2026

### Oturum bilgileri

- **Kullanılan araç:** ChatGPT (Codex çalışma modu). Model sürümü öğrenci tarafından doldurulacak.
- **Çalışmanın amacı:** Teslim kodunu düzenlemek, ölçümleri rapora eklemek ve çalıştırma adımlarını doğrulamak.

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Karşılaştırmalı çalışma ve hata analizi | Test hazırlama, sonuç yorumlama, dokümantasyon | `Rapor.md`, `duzenler.csv` | Altı bağımsız üstten çekim ve sekiz taşma görüntüsü mevcut kodla işlendi. Ölçümler rapora yazıldı. |
| Kaynak kod açıklamaları ve klasör yolları | Kod üretimi, dokümantasyon | `src/otopark.py` | Öğrencinin mevcut kodunun kopyasında önemli fonksiyonların parametreleri açıklandı. Veri ve çıktı yolları teslim düzenine uyarlandı. |
| Kurulum ve örnek çalıştırma | Dokümantasyon, test hazırlama | `requirements.txt`, `README.md` | Kullanılan paket sürümleri kaydedildi. Varsayılan fotoğraf ve açık dosya yolu verilen çağrılar geçici proje düzeninde çalıştırıldı. |

### Yöntem ve ders kapsamına uygunluk

- İki yöntem aynı fotoğraflarda, aynı hizalama ve gerçek etiketlerle karşılaştırıldı. F1 için dolu kutular pozitif sınıf alındı. Boş yer sayısının hatası MAE ile belirtildi.
- Ekip katkıları, öğrencinin bildirdiği görev dağılımına göre rapora yazıldı.

### Literatür taramasına yapay zekâ katkısı

Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar

- Altı bağımsız üstten çekimde her yöntem 36 kutunun tamamını doğru buldu. Boş yer MAE değeri 0,00 oldu. Taşma çekimlerinde arka plan farkı için MAE 2,25 ve Canny için 0,50 ölçüldü.
- D17’nin açılı çekiminde Canny, P2 ve P5’i kaçırdı. Gölgeli D02’de P6’nın ara ayarda yanlış dolu çıkması yeniden üretildi. Son ayarda boş olduğu doğrulandı.
- Kaynak dosyaya yapılan açıklama ve yol değişikliklerinden sonra 56 görüntüde yöntem oranları karşılaştırıldı ve aynı değerler elde edildi. Gölgeli ve açılı bağımsız test çekimlerinin sonuçları doğrulanmadı.




### Öğrencinin dolduracağı bölüm

# Genel öğrenci değerlendirmesi

Projeye başlarken en çok merak ettiğim konu, 45° açıyla çektiğimiz fotoğraflarda programın park yerlerini nasıl bulacağıydı. Her fotoğrafta altı kutuyu tek tek seçmek istemediğim için önce otomatik seçimin nasıl yapılacağını sordum. Eğik çekimde arka sıradaki kutular daha küçük göründüğünden, fotoğrafı doğrudan altı eşit parçaya bölersek sınırların kayacağını anladım. Bu yüzden çizimin dört köşesini bulup perspektifi düzelttikten sonra kutuları ayırmanın mantığını ve kodda bunun nasıl yapıldığını adım adım açıklamasını istedim.

Testlerde en çok dikkatimi çeken hata `D18_degedge` P5’in boş görünmesiydi. Mavi kalemtıraş P2’den P5’e taşıyordu. Benim beklediğim, kalemtıraşın küçük bir kısmı bile çizgiyi geçtiğinde iki kutunun da dolu sayılmasıydı. İlk denemede terminalde P5 için arka plan farkı %7,8, Canny kenar farkı ise %0,6 görünüyordu. İki yöntem de P5’i boş göstermişti. Bu yüzden doluluk eşiğinin düşürülmesini istedim. Daha sonra sonuçları yan yana açtığımda Canny’nin P5’i dolu, arka plan farkının ise hâlâ boş gösterdiğini gördüm. İki yöntemin farkını da bu örnek üzerinden daha iyi anladım. Birinde kutunun ne kadarında görüntünün değiştiğine, diğerinde ise kenarlardaki değişime bakıyoruz.

Gölgeli çekimde bunun tersi bir hata da ortaya çıktı. Yapay zekânın CD02_golge.jpg` üzerinde yaptığı ara denemede boş olan P6 dolu çıkmıştı. Son ayarda P6 doğru şekilde boş bulundu. Bu örnekten, küçük taşmaları yakalamaya çalışırken boş kutuların yanlışlıkla dolu sayılıp sayılmadığını da kontrol etmek gerektiğini öğrendim.

Altı test fotoğrafını `test_1.jpg` ile `test_6.jpg` arasında adlandırmıştım. Program dosya adının sonuna belirli bir ek istediği için hata verdi. Fotoğrafların isimlerini her seferinde değiştirmek yerine `DEFAULT_PHOTO` kısmına doğrudan fotoğrafın adını yazabilmek istedim. Testlerin de tabloda D18’den sonra ayrı gösterilmesini istedim.

Raporu hazırlarken özellikle kutu seçimi, perspektif düzeltme, Canny ve arka plan farkının kodda nasıl uygulandığının açıklanmasını istedim. Bu projede öğrendiğim en önemli şey, yalnızca ekrandaki boş yer sayısına bakarak sonucun doğru olduğuna karar veremeyeceğimdi. Program bir dolu kutuyu boş, bir boş kutuyu da dolu gösterirse toplam yine doğru çıkıyor. Bu yüzden her kutunun sonucunu fotoğraftaki gerçek yerleşimle karşılaştırmak gerekiyor.