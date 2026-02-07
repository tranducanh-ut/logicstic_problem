import osmnx as ox
import networkx as nx
import csv
import time

# Cau hinh
ox.settings.log_console = True
ox.settings.use_cache = True

def main():
    # 1. CAU HINH KHO HANG (CHO BEN THANH)
    kho_lat = 10.7725
    kho_lng = 106.6980
    point_kho = (kho_lat, kho_lng)

    print("=" * 60)
    print("TINH TOAN LO TRINH GIAO HANG TU CHO BEN THANH")
    print("=" * 60)
    
    print("\nBuoc 1: DANG TAI BAN DO KHU VUC TRUNG TAM (2.5KM)...")
    print("Vui long cho... (co the mat 30-60 giay)")
    start_time = time.time()
    
    # Tai ban do ban kinh 2.5km de bao phu tat ca cac diem
    G = ox.graph_from_point(point_kho, dist=2500, network_type='drive')
    
    # Gan trong so thoi gian/toc do
    G = ox.add_edge_speeds(G)
    G = ox.add_edge_travel_times(G)
    
    load_time = time.time() - start_time
    print("Da tai xong ban do! ({:.2f}s)".format(load_time))
    print("   So nut (nodes): {}".format(G.number_of_nodes()))
    print("   So canh (edges): {}".format(G.number_of_edges()))

    # Tim node cua Kho hang tren ban do
    orig_node = ox.distance.nearest_nodes(G, point_kho[1], point_kho[0])

    # 2. DOC FILE CSV VA TINH TOAN
    print("\nBuoc 2: BAT DAU TINH TOAN LO TRINH TU FILE CSV...")
    
    # Thu doc file locations_500.csv truoc, neu khong co thi doc locations.csv
    csv_files = ['locations_500.csv', 'locations.csv']
    csv_file = None
    
    for filename in csv_files:
        try:
            with open(filename, mode='r', encoding='utf-8') as f:
                csv_file = filename
                break
        except FileNotFoundError:
            continue
    
    if csv_file is None:
        print("LOI: Khong tim thay file locations_500.csv hoac locations.csv!")
        print("Hay chay generate_500_testcases.py truoc de tao du lieu.")
        return

    print("Dang doc file: {}".format(csv_file))
    
    results = []
    
    calc_start = time.time()
    count_success = 0
    count_fail = 0
    total_distance = 0
    
    # Mo file CSV
    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        print("\n{:<6} | {:<35} | {:<15}".format('STT', 'DIA DIEM', 'KHOANG CACH (KM)'))
        print("-" * 65)

        for idx, row in enumerate(reader, 1):
            name = row['name']
            lat = float(row['latitude'])
            lng = float(row['longitude'])

            # Tim node dich
            dest_node = ox.distance.nearest_nodes(G, lng, lat)

            try:
                # Tinh do dai duong ngan nhat
                len_m = nx.shortest_path_length(G, orig_node, dest_node, weight='length')
                len_km = len_m / 1000

                # In ket qua ra man hinh (chi in 10 dong dau va 10 dong cuoi)
                total_rows = 500
                if idx <= 10 or idx > (total_rows - 10):
                    print("{:<6} | {:<35} | {:.2f} km".format(idx, name, len_km))
                elif idx == 11:
                    print("{:<6} | {:<35} | {:<15}".format('...', '...', '...'))

                # Luu ket qua
                results.append({
                    'id': row.get('id', idx),
                    'name': name,
                    'latitude': lat,
                    'longitude': lng,
                    'distance_km': round(len_km, 2),
                    'distance_m': round(len_m, 2)
                })
                
                total_distance += len_km
                count_success += 1

            except nx.NetworkXNoPath:
                print("{:<6} | {:<35} | Khong tim thay duong".format(idx, name))
                count_fail += 1

    calc_time = time.time() - calc_start
    
    # 3. THONG KE KET QUA
    print("\n" + "=" * 65)
    print("THONG KE KET QUA")
    print("=" * 65)
    print("Tinh toan thanh cong: {}/{}".format(count_success, count_success + count_fail))
    print("Khong tim thay duong: {} diem".format(count_fail))
    print("Tong quang duong: {:.2f} km".format(total_distance))
    if count_success > 0:
        print("Quang duong trung binh: {:.2f} km".format(total_distance/count_success))
    print("Thoi gian tinh toan: {:.2f}s".format(calc_time))
    if calc_time > 0:
        print("Toc do: {:.2f} diem/giay".format(count_success/calc_time))

    # 4. LUU KET QUA RA FILE
    if results:
        output_file = 'results_' + csv_file
        with open(output_file, mode='w', newline='', encoding='utf-8') as file:
            fieldnames = ['id', 'name', 'latitude', 'longitude', 'distance_km', 'distance_m']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
        print("\nDa luu ket qua vao file: {}".format(output_file))

    print("\n" + "=" * 65)
    print("HOAN TAT!")
    print("=" * 65)

if __name__ == "__main__":
    main()