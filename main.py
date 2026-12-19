import pandas as pd
import py_service.servicce as s
import matplotlib.pyplot as plt
import time
import math

df = pd.read_csv("healthcare_dataset.csv")

# print(df.head())
# print(df.describe())
# print(df.info())

print("=== Naive & Fast ===")
for e in [10, 1000, 100000, 1000000]:
    t = time.perf_counter(); s.naive_power(1.0000001, e); t_naive = time.perf_counter() - t
    t = time.perf_counter(); s.fast_power(1.0000001, e); t_fast = time.perf_counter() - t
    print(f"exp ={e:>9} | [Count] O(n) ={s.linear(e):>8} O(log n) ={s.logn(e):>3} " f"| [Power] naive ={e:>8} fast ={s.count_mults_fast(e):>3}" f"| [Time] naive ={t_naive:>8} fast = {t_fast:>8}")
    
for b, e in [(2, 10), (3, 7), (1.05, 12), (7, 1), (5, 0)]:
    assert math.isclose(s.fast_power(b, e), s.naive_power(b, e))

df['Date of Admission'] = pd.to_datetime(df['Date of Admission'],errors="coerce")
df['Discharge Date'] = pd.to_datetime(df['Discharge Date'], errors="coerce")
df['Admission Month'] = df['Date of Admission'].dt.to_period('M')

monthly_patients = df.groupby("Admission Month").size().rename("total patients").to_frame()

full = monthly_patients.iloc[1:-1]
counts = full['total patients'].values

split = int(len(counts) * 0.8)
train, test = counts[:split], counts[split:]

r_train, start = s.estimate_growth(train)
pred = [s.forecast(start, r_train, k) for k in range(1, len(test) + 1)]
print(f"\nBacktest MAPE: {s.mape(test, pred):.2f}%  (train growth r = {r_train:.4%}/month)")

r, last = s.estimate_growth(counts)
horizon = 12
future_patients = s.forecast(last, r, horizon)
print(f"Monthly growth r = {r:.4%}")
print(f"Projected patterns in {horizon} months: {future_patients}")

df["LOS"] = (df['Discharge Date'] - df['Date of Admission']).dt.days
avg_loss = df['LOS'].mean()
beds = future_patients * avg_loss / 30 / 0.85
med_share = df['Medication'].value_counts(normalize=True)
meds = (med_share * future_patients).round().astype(int)

print(f"Avg length of stay: {avg_loss:.1f} days")
print(f"Beds needed (85% occupancy): {beds:.0f}")
print(f"Medication demand per month:\n", meds)


idx = full.index.astype(str)
plt.figure(figsize=(12, 6))
plt.plot(idx, counts, label="Actual")
plt.plot(idx[split:], pred, "--", label="Forecasting bolo")
plt.xticks(rotation=90, fontsize=6)
plt.legend(); plt.tight_layout(); plt.show()