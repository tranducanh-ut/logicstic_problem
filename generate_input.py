import random
import math
import csv

def generate_random_point(center_lat, center_lon, radius_km):
    radius_deg = radius_km / 111.32
    u = random.random()
    v = random.random()
    w = radius_deg * math.sqrt(u)
    t = 2 * math.pi * v
    x = w * math.cos(t) 
    y = w * math.sin(t)
    new_x = x / math.cos(math.radians(center_lat))
    return (center_lat + y, center_lon + new_x)

# Cấu hình
FILENAME = "input_500_testcases.csv"
TOTAL_CASES = 500
KHO_LAT = 10.7725
KHO_LNG = 106.6980

# Ghi ra file CSV
with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Ghi tiêu đề cột
    writer.writerow(["ID", "Lat", "Lng"])
    
    for i in range(TOTAL_CASES):
        lat, lng = generate_random_point(KHO_LAT, KHO_LNG, 2.0)
        writer.writerow([i + 1, lat, lng])

print(f"✅ Đã sinh xong {TOTAL_CASES} địa điểm vào file '{FILENAME}'")