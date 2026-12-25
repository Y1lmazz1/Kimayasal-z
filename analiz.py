"""Kimyasal İz — ölçüm sayısı ve sınıflandırma başarısı."""
import os
os.environ.setdefault("LOKY_MAX_CPU_COUNT", "1")
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, adjusted_rand_score, silhouette_score
from sklearn.model_selection import train_test_split, RepeatedStratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "rapor"
NAMES = "Alkol|Malik asit|Kül|Kül alkalinitesi|Magnezyum|Toplam fenoller|Flavonoidler|Flavonoid dışı fenoller|Proantosiyaninler|Renk yoğunluğu|Renk tonu|OD280/OD315|Prolin".split("|")
COLORS = ["#853259", "#007d78", "#c16c0f"]


def experiment():
    OUT.mkdir(exist_ok=True)
    x, y = load_wine(return_X_y=True)
    assert np.isfinite(x).all() and len(np.unique(x, axis=0)) == len(x)
    train, test, a, b = train_test_split(x, y, stratify=y, random_state=42, test_size=.25)
    folds = RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=42)
    models = []
    for k in [2, 4, 6, 13]:
        # Seçim ve ölçekleme her katta sadece o katın eğitim verisinden öğrenilir.
        pipe = make_pipeline(SelectKBest(f_classif, k=k), StandardScaler(),
                             LogisticRegression(max_iter=2000))
        scores = cross_validate(pipe, train, a, cv=folds, scoring="f1_macro")["test_score"]
        select, scale, clf = pipe.fit(train, a).steps
        ids = select[1].get_support(indices=True)
        models.append(dict(k=k, ids=ids.tolist(), mean=scale[1].mean_.tolist(),
                           sd=scale[1].scale_.tolist(), weights=clf[1].coef_.tolist(),
                           bias=clf[1].intercept_.tolist(), cv=scores.mean(), spread=scores.std(),
                           pred=pipe.predict(test).tolist()))
    best = max(models, key=lambda m: m["cv"])
    z = StandardScaler().fit_transform(train)
    pca = PCA(n_components=2)
    coords = pca.fit_transform(z)
    variance = pca.explained_variance_ratio_.sum()
    fit = KMeans(3, n_init=30, random_state=42).fit(z)
    ari = adjusted_rand_score(a, fit.labels_)
    sil = silhouette_score(z, fit.labels_)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, labels, name in zip(axes, [a, fit.labels_], ["Gerçek çeşit", "K-Means kümesi"]):
        for i in range(3):
            u = coords[labels == i]
            ax.scatter(*u.T, color=COLORS[i], alpha=.78, label="ABC"[i] if ax==axes[0] else str(i+1))
        ax.set(title=name, xlabel="Birinci bileşen", ylabel="İkinci bileşen")
        ax.legend(ncol=3, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT/"kume.png", dpi=150)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.8))
    for ax, j in zip(axes, models[0]["ids"]+[9]):
        parts = ax.boxplot([train[a==i,j] for i in range(3)], tick_labels=list("ABC"),
                           patch_artist=True, medianprops={"color":"black"})
        for box, color in zip(parts["boxes"], COLORS):
            box.set_facecolor(color)
            box.set_alpha(.55)
        ax.set_title(NAMES[j])
    fig.tight_layout()
    fig.savefig(OUT/"dagilim.png", dpi=150)
    table = ""
    for m in models:
        p = m["pred"]
        features = ", ".join(NAMES[i] for i in m["ids"])
        table += f"| {m['k']} | {m['cv']:.4f} ± {m['spread']:.4f} | {sum(b==p)}/45 | {f1_score(b,p,average='macro'):.4f} | {features} |\n"
    report = f"""# Kimyasal İz • Deney raporu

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
{table}
Doğrulama ortalamasına göre seçilen model **{best['k']} ölçüm** kullanıyor.
Test sonuçları dört sabit seçeneği incelemek için birlikte gösterildi. Seçim doğrulama puanına dayanıyor.
Makro F1 her çeşide aynı ağırlığı verir. Tek bir test hatası doğruluğu yaklaşık 2,22 yüzde puan değiştirir.

Seçilen modelin hata matrisi (satırlar gerçek A/B/C, sütunlar tahmin A/B/C)

```
{confusion_matrix(b,best['pred'])}
```

## Etiketleri gizlersek

![Gerçek çeşitler ve kümeler](kume.png)

K-Means, 13 standartlaştırılmış eğitim değişkeninde üç küme oluşturdu. PCA sadece çizim için kullanıldı.
İki bileşen varyansın %{100*variance:.1f} kadarını gösteriyor. Küme numaraları keyfî olduğu için aynı renk iki grafikte aynı grubu ifade etmeyebilir.
Silüet {sil:.3f}, gerçek çeşitlerle düzeltilmiş Rand indeksi {ari:.3f}. İkinci ölçüde 1 tam uyum, 0 rastgele eşleşme düzeyidir.

## Sınırlar

Bu çalışma kalite veya fiyat tahmin etmez. Ölçüm sayısı laboratuvar maliyetini doğrudan göstermez.
Sonuçlar bu üç çeşitle sınırlıdır. Farklı bölgeler ve üretim yılları için bağımsız veri gerekir.
"""
    (OUT/"deney.md").write_text(report, encoding="utf8")
    data = dict(names=NAMES, models=models, best=best["k"], test=test.tolist(), truth=b.tolist(),
                lo=x.min(0).tolist(), hi=x.max(0).tolist())
    (ROOT/"veri.js").write_text("const D="+json.dumps(data,ensure_ascii=False),encoding="utf8")
    print(table, best["k"], ari, confusion_matrix(b,best["pred"]))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        experiment()

