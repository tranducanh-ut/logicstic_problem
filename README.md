# 🚚 HỆ THỐNG TÍNH TOÁN LỘ TRÌNH GIAO HÀNG

Hệ thống tính toán quãng đường ngắn nhất từ Chợ Bến Thành đến 500 điểm giao hàng ngẫu nhiên trong bán kính 2km.

## 📋 YÊU CẦU HỆ THỐNG

```bash
pip install osmnx networkx matplotlib
```

## 🚀 CÁCH SỬ DỤNG

### Bước 1: Tạo 500 testcase ngẫu nhiên

```bash
python generate_500_testcases.py
```

**Kết quả:** File `locations_500.csv` chứa 500 điểm giao hàng ngẫu nhiên

### Bước 2: Tính toán lộ trình

```bash
python find_path_500.py
```

**Kết quả:** 
- File `results_locations_500.csv` - Kết quả chi tiết quãng đường
- File `map_locations_500.png` - Bản đồ trực quan
- In ra màn hình thống kê tổng quan

## 📂 CẤU TRÚC FILE

### Input: `locations_500.csv`
```csv
id,name,latitude,longitude
1,Điểm giao hàng 1,10.7823,106.7012
2,Điểm giao hàng 2,10.7654,106.6891
...
```

### Output: `results_locations_500.csv`
```csv
id,name,latitude,longitude,distance_km,distance_m
1,Điểm giao hàng 1,10.7823,106.7012,1.23,1234.56
2,Điểm giao hàng 2,10.7654,106.6891,0.87,872.34
...
```

## ⚙️ CẤU HÌNH

### Trong `generate_500_testcases.py`:
- `TOTAL_CASES = 500` - Số lượng testcase
- `KHO_LAT = 10.7725` - Vĩ độ điểm xuất phát (Chợ Bến Thành)
- `KHO_LNG = 106.6980` - Kinh độ điểm xuất phát
- `RADIUS_KM = 2.0` - Bán kính sinh điểm ngẫu nhiên

### Trong `find_path_500.py`:
- Tự động tải bản đồ OSM trong bán kính 2.5km
- Tính đường đi ngắn nhất bằng thuật toán Dijkstra
- Vẽ 50 route đầu tiên lên bản đồ (tránh quá rối)

## 📊 KẾT QUẢ MẪU

```
📊 THỐNG KÊ KẾT QUẢ
=================================================================
✅ Tính toán thành công: 498/500 điểm
❌ Không tìm thấy đường: 2 điểm
📏 Tổng quãng đường: 745.32 km
📏 Quãng đường trung bình: 1.50 km
⏱️  Thời gian tính toán: 12.34s
⚡ Tốc độ: 40.36 điểm/giây
```

## 🗺️ MÔ TẢ THUẬT TOÁN

1. **Tải bản đồ OSM** - Sử dụng OSMnx để tải đồ thị đường đi
2. **Tìm node gần nhất** - Mapping tọa độ GPS sang node trên đồ thị
3. **Shortest Path** - Thuật toán Dijkstra với weight='length'
4. **Visualization** - Vẽ các route lên bản đồ

## 🔧 TÙY CHỈNH

### Thay đổi điểm xuất phát:
Sửa trong cả 2 file:
```python
KHO_LAT = 10.XXXX  # Vĩ độ mới
KHO_LNG = 106.YYYY # Kinh độ mới
```

### Thay đổi số lượng testcase:
```python
TOTAL_CASES = 1000  # Hoặc bất kỳ số nào
```

### Thay đổi bán kính:
```python
RADIUS_KM = 5.0  # Bán kính 5km
```

## ⚠️ LƯU Ý

- Lần đầu chạy sẽ mất thời gian tải bản đồ OSM (khoảng 30-60s)
- Các lần sau sẽ nhanh hơn nhờ cache
- Với 500 điểm, thời gian tính toán khoảng 10-20 giây
- Một số điểm có thể không tìm thấy đường (nằm ngoài vùng đồ thị)

## 📝 GHI CHÚ

- Điểm xuất phát mặc định: Chợ Bến Thành (10.7725, 106.6980)
- Bản đồ sử dụng: OpenStreetMap
- Network type: 'drive' (đường ô tô)
- Distance metric: Euclidean distance (mét)
