# Kimyasal İz

**Yılmaz Arslantürk · Veri Madenciliği**

Üç üzüm çeşidini şarapların kimyasal ölçümleriyle ayırt etmek için 13 değişkenin tamamı gerekli mi? Bu deneyde sınıflandırıcıyı sabit tutup ölçüm sayısını değiştiriyorum.

![Kimyasal İz arayüzü](rapor/demo.png)

## Denemek için

Klasörü bütünüyle indirip çıkartın. index.html dosyasını açın. İnternet veya Python gerekmez. Numune 8 açıkken 2 ve 6 ölçüm arasında geçiş yapın. Kaydırıcıları değiştirerek tahminin hangi yönde değiştiğini inceleyin.

| Ölçüm | Ortalama doğrulama makro F1 | Testte doğru |
|---:|---:|---:|
| 2 | 0,860 | 42/45 |
| 4 | 0,951 | 43/45 |
| 6 | 0,972 | 45/45 |
| 13 | 0,984 | 45/45 |

Altı ölçümle aynı test başarısı elde edildi. Bu küçük test iki modelin genel olarak eşdeğer olduğunu kanıtlamıyor. Doğrulama ortalaması 13 ölçümde en yüksek.



## Yeniden üretme

Windows PowerShell, Python 3.12. Paket kurulumu internet gerektirebilir.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe analiz.py
```

analiz.py veri kontrolünü yapar, ANOVA F ile özellik seçer, standartlaştırır ve lojistik regresyonu beş tekrarlı beş katlı doğrulamayla değerlendirir. K-Means ve PCA ile etiketsiz yapıyı inceler. Grafikler, deney raporu ve veri.js yeniden oluşturulur. model.js tarayıcıda aynı katsayılarla tahmin yapar. Ekran görüntüsü ve açıklama metinleri kayıtlı deney sürümüne aittir.

## Kaynaklar

- [UCI Wine](https://doi.org/10.24432/C5PC7J), S. Aeberhard ve M. Forina, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). scikit-learn load_wine sürümü kullanıldı. Test örnekleri tarayıcı için dönüştürüldü. 0, 1, 2 sınıfları A, B, C olarak gösterildi.
- Caner Erden, *Python ile Veri Madenciliği*, bölümler 3, 6, 7, 9 ve 11.
- Kod ve dokümantasyon hazırlanırken OpenAI Codex desteği kullanıldı.
