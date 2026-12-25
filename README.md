# Jaccard benzerliği ile öğrenci karşılaştırması

Aynı sayıda ders geçen iki öğrenci, aynı dersleri mi geçmiş olur? Program 40 öğrencinin 15 dersteki geçme durumlarını karşılaştırıyor. **780 farklı öğrenci çiftinin ortalama benzerliği %34,70** çıktı.

## En çok ve en az benzeyen öğrenciler

| Öğrenci çifti | Ortak geçilen ders | En az birinin geçtiği ders | Jaccard benzerliği |
|---|---:|---:|---:|
| Hasan ve İrem | 8 | 9 | %88,89 |
| Elif ve Esra | 0 | 12 | %0,00 |

**Hasan ve İrem** en çok benzeyen ikili. Hasan, İrem’in geçtiği sekiz dersin tamamını ve ayrıca Makine Öğrenmesi dersini geçti. Bu yüzden benzerlikleri 8/9 oldu.

**Elif ve Esra** altışar ders geçtiği hâlde ortak geçtikleri tek bir ders bile yok. Bu örnekte iki öğrencinin geçtiği ders sayısı eşitken Jaccard benzerliği sıfır. Ölçü, hangi derslerin ortak olduğunu gösteriyor. Öğrencilerin not ortalaması hakkında bilgi vermiyor.

## Benzerlik ısı haritası

![40 öğrencinin Jaccard benzerliği ve üç kümenin sınırları](isi_haritasi.png)

Koyu mavi yüksek, açık sarı düşük benzerliği gösterir. Beyaz çizgiler üç kümeyi ayırır. Ana köşegende her öğrenci kendisiyle karşılaştırıldığı için benzerlik %100’dür. Ortalamalara ve en yüksek benzerlik hesabına bu hücreler dahil edilmedi.

## Öğrenci kümeleri

Öğrenciler arasındaki uzaklık 1 − Jaccard benzerliği olarak hesaplandı. Hiyerarşik kümelemede her adımda aralarındaki ortalama uzaklık en küçük olan iki grup birleşir. Sonuçları üç ders alanıyla karşılaştırmak için küme sayısı 3 olarak belirlendi.

| Küme | Öğrenci sayısı | Küme içi ortalama benzerlik | Bütün üyelerin geçtiği dersler |
|---|---:|---:|---|
| 1 | 15 | %46,86 | Yazılım Mühendisliği |
| 2 | 13 | %53,38 | Bilgisayar Ağları, İşletim Sistemleri, Bilgisayar Mimarisi |
| 3 | 12 | %50,74 | Makine Öğrenmesi |

En yüksek grup içi benzerlik ikinci kümede görüldü. Bu gruptaki 13 öğrencinin üç sistem dersini de geçmiş olması, her ikilinin en az üç ortak dersi olduğu anlamına geliyor. Veriyi üretirken ders alanlarına göre farklı olasılıklar kullanıldığı için bu ayrışma beklenen bir sonuç.

## Veri ve yöntem

Bu çalışma için Python ile **sentetik veri** üretildi. İsimler kurgusal ve sonuçlar gerçek öğrenci kayıtlarına dayanmıyor. Kitaptaki üç öğrencilik örnek 40 öğrenciye ve 15 derse genişletildi. CSV dosyasında 1 geçti, 0 kaldı anlamına gelir.

Tabloda sırasıyla beş yazılım, beş veri analizi ve beş bilgisayar sistemleri dersi var. Her öğrenciye rastgele bir alan atandı. Seçilen alandaki her ders için geçme olasılığı %85, diğerlerinde %28 olarak belirlendi. Örnekler arasından en yüksek ve en düşük benzerliğin birer çiftte görüldüğü ve üç kümenin de en az dokuz kişi içerdiği bir tablo seçildi. Veri üretiminde kullanılan alan bilgisi kümelemeye girmedi.

Program her öğrencinin geçtiği dersleri bir kümede tutar. İki öğrencinin ortak geçtiği ders sayısını, en az birinin geçtiği ders sayısına böler. İkisinin de kaldığı dersler bu hesaba girmez.

<details>
<summary>Örnek veriyi yeniden üretme</summary>

Aşağıdaki kod, CSV’deki öğrenci ve ders sırasıyla aynı 40 × 15 değer tablosunu üretir. Analizi çalıştırmak için bu adım gerekmez.

```python
from random import Random

rastgele = Random(6425)
alanlar = [i % 3 for i in range(40)]
rastgele.shuffle(alanlar)

veri = []
for alan in alanlar:
    satir = []
    for j in range(15):
        olasilik = 0.85 if j // 5 == alan else 0.28
        satir.append(int(rastgele.random() < olasilik))
    veri.append(satir)
```

</details>

## Çalıştırma

Python 3.12 ile test edildi. Proje klasöründe şu komutları çalıştırın.

```bash
python -m pip install -r requirements.txt
python main.py
```

Program `ogrenciler.csv` dosyasını okur. En yüksek ve en düşük benzerlikleri, küme üyelerini ve ortalamaları terminalde gösterir. Isı haritasını `isi_haritasi.png` adıyla aynı klasöre kaydeder. Yukarıdaki sonuçlar paketteki örnek veriye aittir.

## Kaynak

Caner Erden, *Python ile Veri Madenciliği*, 2. baskı, Kodlab, s. 77–79. Kitaptaki Jaccard benzerliği örneğine ısı haritası ve hiyerarşik kümeleme eklendi.
