import numpy as np
import pandas as pd


def hitung_base(file="healthcare_dataset.csv"):
    df = pd.read_csv(file)
    df["tanggal"] = pd.to_datetime(df["Date of Admission"])

    # bulan pertama dan terakhir tidak penuh, jadi dibuang
    bulanan = df.groupby(df["tanggal"].dt.to_period("M")).size().iloc[1:-1]

    x = np.arange(len(bulanan))
    slope, _ = np.polyfit(x, np.log(bulanan.values), 1)

    base = np.exp(slope)
    r = base - 1
    n0 = bulanan.iloc[-12:].mean()
    return base, r, n0, bulanan


if __name__ == "__main__":
    base, r, n0, bulanan = hitung_base()
    print(f"Jumlah bulan penuh : {len(bulanan)}")
    print(f"Rata-rata per bulan: {bulanan.mean():.1f}")
    print(f"N0 (12 bulan akhir): {n0:.1f}")
    print(f"r per bulan        : {r:.6f}")
    print(f"base = 1 + r       : {base:.6f}")
    print(f"BASIS bilangan bulat: {round(base * 100000)}")