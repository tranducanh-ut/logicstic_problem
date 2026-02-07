import pandas as pd
import numpy as np
from scipy.stats import ttest_rel
from scipy.stats import t
# =========================
# LOAD DATA
# =========================
FILE = "uds-orders-with-dijkstra.csv"
df = pd.read_csv(FILE)

print("So dong du lieu:", len(df))

# =========================
# CAC COT THOI GIAN
# =========================
dijkstra_col = "dijkstra_time_ms"
astar_col = "astar_nx_time_ms"

# Drop NaN
dijkstra_time = df[dijkstra_col].dropna()
astar_time = df[astar_col].dropna()

# =========================
# THONG KE MO TA
# =========================
def describe_time(name, series):
    print(f"\n--- {name} ---")
    print(f"Mean   : {series.mean():.2f} ms")
    print(f"Median : {series.median():.2f} ms")
    print(f"Std Dev: {series.std():.2f} ms")
    print(f"Min    : {series.min():.2f} ms")
    print(f"Max    : {series.max():.2f} ms")

print("\n=== THONG KE THOI GIAN ===")
describe_time("Dijkstra", dijkstra_time)
describe_time("A*", astar_time)

# =========================
# SO SANH CHENH LECH
# =========================
df["time_gap_ms"] = df[astar_col] - df[dijkstra_col]
gap = df["time_gap_ms"].dropna()

print("\n=== A* - Dijkstra (Time Gap) ===")
print(f"Mean gap   : {gap.mean():.2f} ms")
print(f"Median gap : {gap.median():.2f} ms")
print(f"Std Dev    : {gap.std():.2f} ms")
print(f"Min gap    : {gap.min():.2f} ms")
print(f"Max gap    : {gap.max():.2f} ms")

# =========================
# SPEEDUP
# =========================
# =========================
# CLEAN DATA FOR TESTING
# =========================
mask = (
    df[astar_col].notna() &
    df[dijkstra_col].notna() &
    (df[astar_col] != df[dijkstra_col])
)

astar_clean = df.loc[mask, astar_col]
dijkstra_clean = df.loc[mask, dijkstra_col]

print(f"So cap hop le cho test: {len(astar_clean)}")
speedup = (df[dijkstra_col] / df[astar_col]).dropna()

print("\n=== SPEEDUP (Dijkstra / A*) ===")
print(f"Mean speedup   : {speedup.mean():.2f}x")
print(f"Median speedup : {speedup.median():.2f}x")

t_stat, p_t = ttest_rel(astar_clean, dijkstra_clean)

print("Paired t-test")
print("t-statistic:", t_stat)
print("p-value    :", p_t)

speedup = dijkstra_clean / astar_clean

mean = speedup.mean()
std = speedup.std(ddof=1)
n = len(speedup)

ci_low, ci_high = t.interval(
    0.95, n-1,
    loc=mean,
    scale=std/np.sqrt(n)
)

print(f"95% CI for speedup: [{ci_low:.3f}, {ci_high:.3f}]")



corr_d = df.loc[mask, "dijkstra_distance_km"].corr(dijkstra_clean)
corr_a = df.loc[mask, "dijkstra_distance_km"].corr(astar_clean)

print("Corr(distance, Dijkstra time):", corr_d)
print("Corr(distance, A* time)      :", corr_a)