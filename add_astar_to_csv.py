import osmnx as ox
import networkx as nx
import pandas as pd
import time
from math import radians, sin, cos, sqrt, atan2

# =========================
# OSM CONFIG
# =========================
ox.settings.log_console = True
ox.settings.use_cache = True

# =========================
# HAVERSINE HEURISTIC
# =========================
def haversine(lat1, lon1, lat2, lon2):
    R = 6371000  # meters
    phi1, phi2 = radians(lat1), radians(lat2)
    dphi = radians(lat2 - lat1)
    dlambda = radians(lon2 - lon1)

    a = sin(dphi / 2) ** 2 + cos(phi1) * cos(phi2) * sin(dlambda / 2) ** 2
    return 2 * R * atan2(sqrt(a), sqrt(1 - a))

# =========================
# MAIN
# =========================
def main():
    INPUT_FILE = "uds-orders-with-dijkstra.csv"

    print("=== DOC FILE CSV ===")
    df = pd.read_csv(INPUT_FILE, engine="python", on_bad_lines="skip")
    print("So dong doc duoc:", len(df))

    # =========================
    # LOAD OSM GRAPH
    # =========================
    print("\n=== DANG TAI BAN DO OSM TPHCM ===")
    t0 = time.time()

    G = ox.graph_from_place(
        "Ho Chi Minh City, Vietnam",
        network_type="drive",
        simplify=True
    )

    print(f"Tai xong OSM ({time.time() - t0:.1f}s)")
    print(f"Nodes: {G.number_of_nodes()} | Edges: {G.number_of_edges()}")

    # =========================
    # HEURISTIC FUNCTION
    # =========================
    def heuristic(u, v):
        return haversine(
            G.nodes[u]["y"], G.nodes[u]["x"],
            G.nodes[v]["y"], G.nodes[v]["x"]
        )

    astar_distances = []
    astar_times = []

    print("\n=== BAT DAU CHAY A* (NETWORKX) ===")
    start_total = time.time()

    for i, (_, row) in enumerate(df.iterrows(), start=1):
        try:
            t_start = time.perf_counter()

            start_node = ox.distance.nearest_nodes(
                G, row["senderLng"], row["senderLat"]
            )
            end_node = ox.distance.nearest_nodes(
                G, row["receiverLng"], row["receiverLat"]
            )

            dist_m = nx.astar_path_length(
                G,
                start_node,
                end_node,
                heuristic=heuristic,
                weight="length"
            )

            t_end = time.perf_counter()

            astar_distances.append(round(dist_m / 1000, 3))
            astar_times.append(round((t_end - t_start) * 1000, 2))  # ms

        except Exception:
            astar_distances.append(None)
            astar_times.append(None)

        if i % 50 == 0 or i == 1:
            elapsed = time.time() - start_total
            print(f"[{i}/{len(df)}] elapsed = {elapsed:.1f}s")

    total_time = time.time() - start_total

    # =========================
    # SAVE (GHI ĐÈ FILE CŨ)
    # =========================
    df["astar_nx_distance_km"] = astar_distances
    df["astar_nx_time_ms"] = astar_times
    df.to_csv(INPUT_FILE, index=False)

    print("\n=== HOAN TAT ===")
    print("Da them 2 cot:")
    print(" - astar_nx_distance_km")
    print(" - astar_nx_time_ms")
    print(f"TONG THOI GIAN CHAY: {total_time:.2f} giay")
    print(f"TOC DO TRUNG BINH: {len(df) / total_time:.2f} diem/giay")

# =========================
if __name__ == "__main__":
    main()
