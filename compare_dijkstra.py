import osmnx as ox
import pandas as pd
import heapq
import time

ox.settings.log_console = True
ox.settings.use_cache = True

# =========================
# DIJKSTRA TU VIET (GIU NGUYEN)
# =========================
def dijkstra_tu_viet(G, start_node, end_node):
    distances = {node: float('inf') for node in G.nodes()}
    distances[start_node] = 0
    pq = [(0, start_node)]
    visited = set()

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        if current_node == end_node:
            return current_dist  # meter

        if current_node in visited:
            continue

        visited.add(current_node)

        for neighbor in G.neighbors(current_node):
            edge_data = G.get_edge_data(current_node, neighbor)

            min_length = float('inf')
            for k in edge_data:
                length = edge_data[k].get("length", float("inf"))
                if length < min_length:
                    min_length = length

            new_dist = current_dist + min_length

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return None  # khong co duong

# =========================
# MAIN
# =========================
def main():
    INPUT_FILE = "uds-orders-aug2024.csv"
    OUTPUT_FILE = "uds-orders-with-dijkstra.csv"

    print("=== DOC FILE CSV ===")
    df = pd.read_csv(INPUT_FILE)
    print("So dong:", len(df))

    # =========================
    # TAI BAN DO OSM (TPHCM + LAN CAN)
    # =========================
    print("\n=== DANG TAI BAN DO OSM ===")
    start = time.time()

    G = ox.graph_from_place(
        "Ho Chi Minh City, Vietnam",
        network_type="drive",
        simplify=True
    )

    print(f"Tai xong OSM ({time.time() - start:.1f}s)")
    print(f"Nodes: {G.number_of_nodes()} | Edges: {G.number_of_edges()}")

    distances_km = []
    dijkstra_times_ms = []   # 👈 THÊM

    print("\n=== BAT DAU TINH DUONG (DIJKSTRA TU VIET) ===")

    start_total = time.time()   # 👈 TỔNG THỜI GIAN

    for idx, row in df.iterrows():
        t_start = time.time()   # 👈 THỜI GIAN 1 QUERY

        try:
            sender_lat = float(row["senderLat"])
            sender_lng = float(row["senderLng"])
            receiver_lat = float(row["receiverLat"])
            receiver_lng = float(row["receiverLng"])

            start_node = ox.distance.nearest_nodes(G, sender_lng, sender_lat)
            end_node = ox.distance.nearest_nodes(G, receiver_lng, receiver_lat)

            dist_m = dijkstra_tu_viet(G, start_node, end_node)

            if dist_m is None:
                distances_km.append(None)
            else:
                distances_km.append(round(dist_m / 1000, 3))

        except Exception:
            distances_km.append(None)

        t_end = time.time()
        dijkstra_times_ms.append(round((t_end - t_start) * 1000, 2))  # 👈 ms

        if idx % 50 == 0:
            elapsed = time.time() - start_total
            print(f"Da xu ly {idx}/{len(df)} dong | elapsed = {elapsed:.1f}s")

    total_time = time.time() - start_total

    # =========================
    # GHI FILE
    # =========================
    df["dijkstra_distance_km"] = distances_km
    df["dijkstra_time_ms"] = dijkstra_times_ms   # 👈 CỘT THỜI GIAN

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n=== HOAN TAT ===")
    print("File output:", OUTPUT_FILE)
    print("Cot moi:")
    print(" - dijkstra_distance_km")
    print(" - dijkstra_time_ms")

    print(f"TONG THOI GIAN CHAY: {total_time:.2f} giay")
    print(f"THOI GIAN TRUNG BINH / DON: {(total_time / len(df)) * 1000:.2f} ms")
    print(f"TOC DO TRUNG BINH: {len(df) / total_time:.2f} diem/giay")

# =========================
if __name__ == "__main__":
    main()
