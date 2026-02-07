import random
import math
import csv

def generate_random_point(center_lat, center_lon, radius_km):
    """
    Tạo điểm ngẫu nhiên trong bán kính radius_km từ tâm (center_lat, center_lon)
    """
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
FILENAME = "locations_500.csv"
TOTAL_CASES = 500
KHO_LAT = 10.7725  # Chợ Bến Thành
KHO_LNG = 106.6980
RADIUS_KM = 2.0

print(f"🔄 Đang sinh {TOTAL_CASES} địa điểm ngẫu nhiên trong bán kính {RADIUS_KM}km...")

# Ghi ra file CSV với format phù hợp
with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Ghi tiêu đề cột (phải có name, latitude, longitude)
    writer.writerow(["id", "name", "latitude", "longitude"])
    
    for i in range(TOTAL_CASES):
        lat, lng = generate_random_point(KHO_LAT, KHO_LNG, RADIUS_KM)
        location_id = i + 1
        location_name = f"Điểm giao hàng {location_id}"
        writer.writerow([location_id, location_name, lat, lng])

print(f"✅ Đã sinh xong {TOTAL_CASES} địa điểm vào file '{FILENAME}'")
print(f"📍 Điểm xuất phát: Chợ Bến Thành ({KHO_LAT}, {KHO_LNG})")
print(f"📏 Bán kính: {RADIUS_KM} km")