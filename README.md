# Jaccard benzerliği ile öğrenci karşılaştırması

Bu uygulama öğrencilerin geçtiği dersleri karşılaştırır ve her öğrenci çifti için Jaccard benzerliğini yüzde olarak gösterir.

## Çalıştırma

Proje klasöründe `python main.py` komutunu çalıştırın. Ek kütüphane gerekmez.

Farklı verilerle denemek için `ogrenciler.csv` dosyasını düzenleyebilirsiniz. İlk sütuna benzersiz öğrenci adlarını, ders sütunlarına ise geçtiği dersler için 1, kaldığı dersler için 0 girin.

## Örnek çıktı

```text
Jaccard benzerliği
Hasan ve Hüseyin - %66,67
Hasan ve Ayşe - %25,00
Hüseyin ve Ayşe - %0,00
```

## Kaynak

Caner Erden, *Python ile Veri Madenciliği*, 2. baskı, Kodlab, s. 77–79.
