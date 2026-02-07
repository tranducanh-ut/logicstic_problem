import pandas as pd
import numpy as np

import osmnx as ox
import pandana as pdna

from scipy.spatial import cKDTree
from pyproj import Transformer

# ======================================================
# 1) FILE INPUT / OUTPUT
# ======================================================
INPUT_CSV  = "uds-orders-with-dijkstra.csv"
OUTPUT_CSV = "uds-orders-with-dijkstra-ch.csv"

df = pd.read_csv(INPUT_CSV)

# đảm bảo tọa độ là số
for col in ["senderLat", "senderLng", "receiverLat", "receiverLng"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df_valid = df.dropna(
    subset=["senderLat", "senderLng", "receiverLat", "receiverLng"]
).copy()

# ======================================================
# 2) LOAD ROAD GRAPH (OSM)
# ======================================================
all_lat = pd.concat([df_valid["senderLat"], df_valid["receiverLat"]])
all_lng = pd.concat([df_valid["senderLng"], df_valid["receiverLng"]])

BUFFER = 0.02
north, south = all_lat.max() + BUFFER, all_lat.min() - BUFFER
east, west   = all_lng.max() + BUFFER, all_lng.min() - BUFFER

ox.settings.use_cache = True
ox.settings.log_console = True

G = ox.graph_from_bbox(
    north, south, east, west,
    network_type="drive",
    simplify=True
)

G = ox.project_graph(G)

nodes, edges = ox.graph_to_gdfs(G, nodes=True, edges=True)

# ======================================================
# 3) BUILD CH NETWORK (Pandana)
# ======================================================
node_xy = np.column_stack((nodes["x"].values, nodes["y"].values))
node_ids = nodes.index.to_numpy()
id_map = pd.Series(np.arange(len(node_ids)), index=node_ids)

edges = edges.reset_index()[["u", "v", "length"]]
edges["u"] = id_map.loc[edges["u"]].values
edges["v"] = id_map.loc[edges["v"]].values
edges = edges.groupby(["u", "v"], as_index=False)["length"].min()

net = pdna.Network(
    node_xy[:, 0],
    node_xy[:, 1],
    edges["u"].values,
    edges["v"].values,
    edges["length"].values
)

# ======================================================
# 4) SNAP GPS → NEAREST NODE
# ======================================================
tree = cKDTree(node_xy)
transformer = Transformer.from_crs("EPSG:4326", nodes.crs, always_xy=True)

def snap(lat, lng):
    x, y = transformer.transform(lng, lat)
    _, idx = tree.query([x, y], k=2)
    return idx

s_idx = np.array([
    snap(lat, lng)[0]
    for lat, lng in zip(df_valid.senderLat, df_valid.senderLng)
])

r_idx = np.array([
    snap(lat, lng)[0]
    for lat, lng in zip(df_valid.receiverLat, df_valid.receiverLng)
])

# tránh sender = receiver cùng node
same = s_idx == r_idx
r_idx[same] = [
    snap(lat, lng)[1]
    for lat, lng in zip(
        df_valid.receiverLat[same],
        df_valid.receiverLng[same]
    )
]

# ======================================================
# 5) COMPUTE CH DISTANCE
# ======================================================
dist_m = net.shortest_path_lengths(s_idx, r_idx)
df_valid["ch_distance_km"] = dist_m / 1000

# ======================================================
# 6) MERGE + INSERT COLUMN AFTER A*
# ======================================================
df_out = df.copy()
df_out.loc[df_valid.index, "ch_distance_km"] = df_valid["ch_distance_km"]

# chèn cột ngay sau astar_nx_distance_km
if "astar_nx_distance_km" in df_out.columns:
    pos = df_out.columns.get_loc("astar_nx_distance_km") + 1
    col = df_out.pop("ch_distance_km")
    df_out.insert(pos, "ch_distance_km", col)

df_out.to_csv(OUTPUT_CSV, index=False)

print("✅ DONE")
print("📁 Output file:", OUTPUT_CSV)
