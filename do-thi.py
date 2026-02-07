import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATA
# =========================
FILE = "uds-orders-with-dijkstra.csv"  # file của bạn
df = pd.read_csv(FILE)

# =========================
# LAY COT THOI GIAN
# =========================
dijkstra = df["dijkstra_time_ms"].dropna()
astar = df["astar_nx_time_ms"].dropna()
gap = astar - dijkstra

# =========================
# 1. HISTOGRAM THOI GIAN
# =========================
plt.figure()
plt.hist(dijkstra, bins=50, alpha=0.5, label="Dijkstra")
plt.hist(astar, bins=50, alpha=0.5, label="A*")
plt.xlabel("Execution Time (ms)")
plt.ylabel("Frequency")
plt.title("Execution Time Distribution")
plt.legend()
plt.show()

# =========================
# 2. BOXPLOT SO SANH
# =========================
plt.figure()
plt.boxplot([dijkstra, astar], labels=["Dijkstra", "A*"])
plt.ylabel("Execution Time (ms)")
plt.title("Execution Time Comparison (Boxplot)")
plt.show()

# =========================
# 3. HISTOGRAM CHENH LECH
# =========================
plt.figure()
plt.hist(gap.dropna(), bins=50)
plt.xlabel("Time Gap (A* - Dijkstra) (ms)")
plt.ylabel("Frequency")
plt.title("Time Difference Distribution")
plt.show()
