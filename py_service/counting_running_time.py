import time
import numpy as np
import matplotlib.pyplot as plt
from py_service.algoritma import (iteratif_naif, iteratif_cepat, rekursif_naif,
                       rekursif_cepat, linear_count, fast_count)

BASIS = 99931
UKURAN = ([1] + list(range(10, 101, 10)) + list(range(200, 1001, 100))
          + list(range(2000, 10001, 1000)))

ALGO = {
    "Iteratif naif": iteratif_naif,
    "Rekursif naif": rekursif_naif,
    "Iteratif cepat": iteratif_cepat,
    "Rekursif cepat": rekursif_cepat,
}


def ukur(f, n, ulang=5):
    t0 = time.perf_counter()
    f(BASIS, n)
    putaran = int(min(2000, max(1, 0.005 / max(time.perf_counter() - t0, 1e-7))))
    hasil = []
    for _ in range(ulang):
        t = time.perf_counter()
        for _ in range(putaran):
            f(BASIS, n)
        hasil.append((time.perf_counter() - t) / putaran)
    return sorted(hasil)[ulang // 2] * 1e6


def main():
    for n in [0, 1, 2, 7, 64, 100, 255]:
        assert len({f(3, n) for f in ALGO.values()}) == 1

    waktu = {nama: [] for nama in ALGO}
    print(f"{'n':>7}" + "".join(f"{nama:>17}" for nama in ALGO))
    for n in UKURAN:
        for nama, f in ALGO.items():
            waktu[nama].append(ukur(f, n))
        print(f"{n:>7}" + "".join(f"{waktu[nama][-1]:17.1f}" for nama in ALGO))

    print(f"\n{'n':>7}{'naif':>8}{'cepat':>8}{'naif/n':>9}{'cepat/log2(n)':>15}")
    for n in [10, 100, 1000, 10000]:
        a, b = linear_count(n), fast_count(n)
        print(f"{n:>7}{a:>8}{b:>8}{a / n:>9.2f}{b / np.log2(n):>15.2f}")

    n = np.array(UKURAN, dtype=float)
    besar = n >= 100
    print()
    for nama in ALGO:
        k = np.polyfit(np.log(n[besar]), np.log(waktu[nama])[besar], 1)[0]
        print(f"{nama:<15} kemiringan log-log = {k:.2f}")

    warna = {"Iteratif naif": "#888888", "Rekursif naif": "#888888",
             "Iteratif cepat": "#2563eb", "Rekursif cepat": "#2563eb"}
    garis = {"Iteratif naif": "-", "Rekursif naif": "--",
             "Iteratif cepat": "-", "Rekursif cepat": "--"}
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    for nama in ALGO:
        ax[0].plot(UKURAN, waktu[nama], garis[nama], color=warna[nama], marker="o", ms=3, label=nama)
        ax[1].loglog(UKURAN, waktu[nama], garis[nama], color=warna[nama], marker="o", ms=3, label=nama)
    ax[2].loglog(UKURAN, [linear_count(k) for k in UKURAN], color="#888888", marker="o", ms=3, label="naif")
    ax[2].loglog(UKURAN, [fast_count(k) for k in UKURAN], color="#2563eb", marker="o", ms=3, label="cepat")
    for a, judul, y in zip(ax, ["Running time (linear)", "Running time (log-log)", "Jumlah perkalian"],
                           ["waktu (µs)", "waktu (µs)", "perkalian"]):
        a.set_title(judul)
        a.set_xlabel("n")
        a.set_ylabel(y)
        a.grid(alpha=0.3)
        a.legend()
    plt.tight_layout()
    plt.savefig("grafik_running_time.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
