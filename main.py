import csv
from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.cluster.hierarchy import cut_tree, leaves_list, linkage
from scipy.spatial.distance import squareform

KLASOR = Path(__file__).resolve().parent


def veri_oku():
    ogrenciler = {}
    with (KLASOR / "ogrenciler.csv").open(encoding="utf-8-sig", newline="") as dosya:
        okuyucu = csv.reader(dosya)
        dersler = next(okuyucu)[1:]
        if not dersler or len(set(dersler)) != len(dersler):
            raise ValueError("Ders adları benzersiz olmalı.")

        for satir in okuyucu:
            if not satir:
                continue
            ad, *durumlar = satir
            if not ad or ad in ogrenciler:
                raise ValueError("Her öğrencinin adı dolu ve benzersiz olmalı.")
            if len(durumlar) != len(dersler) or any(d not in ("0", "1") for d in durumlar):
                raise ValueError(f"{ad} için her derse 0 veya 1 girilmeli.")
            ogrenciler[ad] = {ders for ders, d in zip(dersler, durumlar) if d == "1"}
    return ogrenciler


def jaccard(a, b):
    if not (a | b):
        raise ValueError("İki öğrencinin de geçtiği ders yoksa benzerlik tanımsızdır.")
    return len(a & b) / len(a | b)


def yuzde(oran):
    return f"%{oran * 100:.2f}".replace(".", ",")


def isi_haritasi(adlar, matris, sira, gruplar):
    etiketler = [adlar[i] for i in sira]
    fig, ax = plt.subplots(figsize=(11, 11))
    grafik = ax.imshow(matris[np.ix_(sira, sira)], cmap="YlGnBu", vmin=0, vmax=1)
    ax.set_xticks(range(len(adlar)), etiketler, rotation=90, fontsize=9)
    ax.set_yticks(range(len(adlar)), etiketler, fontsize=9)
    ax.tick_params(length=0, pad=5)
    ax.set_title("Geçilen derslere göre Jaccard benzerliği", loc="left",
                 fontsize=18, fontweight="bold", pad=40, color="#15324a")

    baslangic = 0
    for no, grup in enumerate(gruplar, 1):
        bitis = baslangic + len(grup)
        if baslangic:
            ax.axhline(baslangic - 0.5, color="white", lw=2)
            ax.axvline(baslangic - 0.5, color="white", lw=2)
        orta = (baslangic + bitis - 1) / 2
        ax.text(orta, -1.2, f"Küme {no}  ·  {len(grup)} kişi", ha="center",
                color="#17516c", fontsize=11, fontweight="bold")
        baslangic = bitis

    renk = fig.colorbar(grafik, ax=ax, fraction=0.035, pad=0.025)
    renk.set_ticks([0, 0.25, 0.5, 0.75, 1], labels=["%0", "%25", "%50", "%75", "%100"])
    fig.savefig(KLASOR / "isi_haritasi.png", dpi=160, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def main():
    ogrenciler = veri_oku()
    adlar = list(ogrenciler)
    n = len(adlar)
    if n < 3:
        raise ValueError("Üç küme için en az üç öğrenci gerekli.")

    # Her çifti bir kere hesaplayıp matrisin iki tarafına yaz.
    matris = np.eye(n)
    ciftler = {}
    for i, j in combinations(range(n), 2):
        a, b = adlar[i], adlar[j]
        oran = jaccard(ogrenciler[a], ogrenciler[b])
        matris[i, j] = matris[j, i] = oran
        ciftler[a, b] = oran

    print(f"{n} öğrenci, {len(ciftler)} farklı öğrenci çifti")
    print("Ortalama benzerlik", yuzde(sum(ciftler.values()) / len(ciftler)))
    for baslik, deger in [("En yüksek", max(ciftler.values())), ("En düşük", min(ciftler.values()))]:
        for (a, b), oran in ciftler.items():
            if oran == deger:
                ortak = ogrenciler[a] & ogrenciler[b]
                toplam = ogrenciler[a] | ogrenciler[b]
                print(f"{baslik}: {a} ve {b} - {yuzde(oran)} ({len(ortak)}/{len(toplam)} ders)")

    # Benzerliği uzaklığa dönüştürüp ortalama bağlantıyla üç küme oluştur.
    agac = linkage(squareform(1 - matris), method="average", optimal_ordering=True)
    sira = leaves_list(agac)
    etiket = cut_tree(agac, n_clusters=3).ravel()
    gruplar = []
    for kod in dict.fromkeys(etiket[sira]):
        grup = [i for i in sira if etiket[i] == kod]
        gruplar.append(grup)
        print(f"\nKüme {len(gruplar)} ({len(grup)} kişi):", ", ".join(adlar[i] for i in grup))
        if len(grup) > 1:
            ortalama = np.mean([matris[i, j] for i, j in combinations(grup, 2)])
            print("Küme içi ortalama benzerlik", yuzde(ortalama))

    isi_haritasi(adlar, matris, sira, gruplar)
    print("\nGrafik isi_haritasi.png dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
