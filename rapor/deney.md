# Kimyasal İz • Deney raporu

## Ölçüm sayısı başarıyı nasıl değiştiriyor?

178 örnek, 13 sayısal değişken ve üç üzüm çeşidi var. A, B ve C sırasıyla 59, 71 ve 48 örnek içeriyor.
Eksik değer ve tekrarlanan ölçüm satırı bulunmadı. Uç değerleri ölçüm hatası olduğuna dair kanıt olmadığı için korudum.
Sınıf oranlarını koruyarak 133 örneği eğitim, 45 örneği test için ayırdım.

![Eğitim verisinde dağılımlar](dagilim.png)

Kutular ortadaki %50'yi, iç çizgiler medyanı gösterir. Dikey ölçekler farklıdır.
Prolin gibi büyük değerlerin modele etkisini dengelemek için her sütundan eğitim ortalamasını çıkarıp standart sapmasına böldüm.

## Kontrollü karşılaştırma

Her deneyde aynı lojistik regresyonu ve aynı bölmeleri kullandım. ANOVA F puanı sınıflar arasındaki değişkenliği sınıf içindeki değişkenliğe göre ölçer.
En yüksek puanlı k sütun her eğitim katında yeniden seçildi. Son sütun 133 örneğin tamamında yapılan seçimi gösterir.
Beş katlı çapraz doğrulamayı beş kez tekrarladım. ± işareti 25 skorun standart sapmasını gösterir.

| Ölçüm | Doğrulama makro F1 | Test doğru | Test makro F1 | Seçilenler |
|---:|---:|---:|---:|---|
| 2 | 0.8598 ± 0.0430 | 42/45 | 0.9355 | Flavonoidler, Prolin |
| 4 | 0.9513 ± 0.0306 | 43/45 | 0.9596 | Flavonoidler, Renk yoğunluğu, OD280/OD315, Prolin |
| 6 | 0.9723 ± 0.0281 | 45/45 | 1.0000 | Alkol, Flavonoidler, Renk yoğunluğu, Renk tonu, OD280/OD315, Prolin |
| 13 | 0.9837 ± 0.0184 | 45/45 | 1.0000 | Alkol, Malik asit, Kül, Kül alkalinitesi, Magnezyum, Toplam fenoller, Flavonoidler, Flavonoid dışı fenoller, Proantosiyaninler, Renk yoğunluğu, Renk tonu, OD280/OD315, Prolin |

Doğrulama ortalamasına göre seçilen model **13 ölçüm** kullanıyor.
Test sonuçları dört sabit seçeneği incelemek için birlikte gösterildi. Seçim doğrulama puanına dayanıyor.
Makro F1 her çeşide aynı ağırlığı verir. Tek bir test hatası doğruluğu yaklaşık 2,22 yüzde puan değiştirir.

Seçilen modelin hata matrisi (satırlar gerçek A/B/C, sütunlar tahmin A/B/C)

```
[[15  0  0]
 [ 0 18  0]
 [ 0  0 12]]
```

## Etiketleri gizlersek

![Gerçek çeşitler ve kümeler](kume.png)

K-Means, 13 standartlaştırılmış eğitim değişkeninde üç küme oluşturdu. PCA sadece çizim için kullanıldı.
İki bileşen varyansın %55.0 kadarını gösteriyor. Küme numaraları keyfî olduğu için aynı renk iki grafikte aynı grubu ifade etmeyebilir.
Silüet 0.288, gerçek çeşitlerle düzeltilmiş Rand indeksi 0.908. İkinci ölçüde 1 tam uyum, 0 rastgele eşleşme düzeyidir.

## Sınırlar

Bu çalışma kalite veya fiyat tahmin etmez. Ölçüm sayısı laboratuvar maliyetini doğrudan göstermez.
Sonuçlar bu üç çeşitle sınırlıdır. Farklı bölgeler ve üretim yılları için bağımsız veri gerekir.
