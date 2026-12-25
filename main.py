import csv
from itertools import combinations
from pathlib import Path


def jaccard(dersler1, dersler2):
    birlesim = dersler1 | dersler2
    if not birlesim:
        return None
    return len(dersler1 & dersler2) / len(birlesim)


dosya = Path(__file__).with_name("ogrenciler.csv")
ogrenciler = {}

with dosya.open(encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.reader(f)
    dersler = next(okuyucu)[1:]

    for satir in okuyucu:
        if not satir:
            continue
        ad, *durumlar = satir
        if len(durumlar) != len(dersler) or any(d not in ("0", "1") for d in durumlar):
            raise ValueError(f"{ad} için her derse 0 veya 1 girilmeli.")

        ogrenciler[ad] = {ders for ders, durum in zip(dersler, durumlar) if durum == "1"}

print("Jaccard benzerliği")
for ad1, ad2 in combinations(ogrenciler, 2):
    oran = jaccard(ogrenciler[ad1], ogrenciler[ad2])
    sonuc = "Tanımsız" if oran is None else f"%{oran * 100:.2f}".replace(".", ",")
    print(f"{ad1} ve {ad2} - {sonuc}")
