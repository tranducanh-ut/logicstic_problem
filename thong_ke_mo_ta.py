import pandas as pd
import numpy as np
from scipy.stats import wilcoxon
# =========================
# LOAD DATA
# =========================
INPUT_FILE = "uds-orders-with-dijkstra.csv"

print("=" * 70)
print("LOAD DATA")
print("=" * 70)

df = pd.read_csv(INPUT_FILE)
print(f"So dong du lieu: {len(df)}")

# =========================
# PREPROCESS
# =========================
# shippingDistance gốc là mét → đổi sang km
if "shippingDistance" in df.columns:
    df["shippingDistance_km"] = df["shippingDistance"] / 1000

cols = [
    "shippingDistance_km",
    "dijkstra_distance_km",
    "astar_nx_distance_km"
]

cols = [c for c in cols if c in df.columns]
print("Cac cot phan tich:", cols)

# =========================
# DESCRIPTIVE STATISTICS
# =========================
print("\n" + "=" * 70)
print("THONG KE MO TA (DESCRIPTIVE STATISTICS)")
print("=" * 70)

for col in cols:
    print(f"\n--- {col} ---")
    series = df[col].dropna()

    print(f"Count   : {len(series)}")
    print(f"Min     : {series.min():.3f}")
    print(f"Q1 (25%): {series.quantile(0.25):.3f}")
    print(f"Median  : {series.median():.3f}")
    print(f"Mean    : {series.mean():.3f}")
    print(f"Q3 (75%): {series.quantile(0.75):.3f}")
    print(f"Max     : {series.max():.3f}")
    print(f"Std Dev : {series.std():.3f}")

# =========================
# GAP ANALYSIS
# =========================
print("\n" + "=" * 70)
print("PHAN TICH CHENH LECH (GAP ANALYSIS)")
print("=" * 70)

if "dijkstra_distance_km" in df.columns:
    gap_dij = df["dijkstra_distance_km"] - df["shippingDistance_km"]
    gap_dij = gap_dij.dropna()

    print("\n--- Dijkstra vs Thuc te (shippingDistance) ---")
    print(f"Mean gap   : {gap_dij.mean():.3f} km")
    print(f"Median gap: {gap_dij.median():.3f} km")
    print(f"Std Dev   : {gap_dij.std():.3f} km")
    print(f"Min gap   : {gap_dij.min():.3f} km")
    print(f"Max gap   : {gap_dij.max():.3f} km")

if "astar_nx_distance_km" in df.columns:
    gap_astar = df["astar_nx_distance_km"] - df["dijkstra_distance_km"]
    gap_astar = gap_astar.dropna()

    print("\n--- A* vs Dijkstra ---")
    print(f"Mean gap   : {gap_astar.mean():.3f} km")
    print(f"Median gap: {gap_astar.median():.3f} km")
    print(f"Std Dev   : {gap_astar.std():.3f} km")
    print(f"Min gap   : {gap_astar.min():.3f} km")
    print(f"Max gap   : {gap_astar.max():.3f} km")

# =========================
# MODEL COMPARISON
# =========================
print("\n" + "=" * 70)
print("SO SANH MO HINH")
print("=" * 70)

if "astar_nx_distance_km" in df.columns:
    better_astar = (
        df["astar_nx_distance_km"] < df["dijkstra_distance_km"]
    ).mean() * 100

    print(f"A* ngan hon Dijkstra trong: {better_astar:.2f}% don hang")

print("\nHOAN TAT THONG KE")
print("=" * 70)
stat, p = wilcoxon(
    df["astar_nx_time_ms"],
    df["dijkstra_time_ms"]
)

print("Wilcoxon test")
print("Statistic:", stat)
print("p-value :", p)