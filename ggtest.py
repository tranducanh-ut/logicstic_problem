import csv
import webbrowser
import time

def check_osm_results():
    """Doc ket qua tu OSMnx va so sanh voi Google Maps"""
    
    print("=" * 70)
    print("KIEM TRA KET QUA OSMnx VOI GOOGLE MAPS")
    print("=" * 70)
    
    # Doc ket qua OSMnx
    try:
        with open('results_locations_500.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            results = list(reader)
        print("\nDa doc {} ket qua tu OSMnx".format(len(results)))
    except FileNotFoundError:
        print("Khong tim thay file results_locations_500.csv")
        print("Hay chay find-path.py truoc!")
        return
    
    # Chon ngau nhien mot so diem de kiem tra
    print("\nBan muon kiem tra bao nhieu diem?")
    print("(Se mo Google Maps tren trinh duyet de so sanh)")
    num = input("Nhap so (khuyến nghị 5-10): ").strip()
    
    if not num.isdigit():
        num = 5
    else:
        num = int(num)
    
    # Lay cac diem dau tien
    check_points = results[:num]
    
    print("\nSe kiem tra {} diem dau tien...".format(num))
    print("\n{:<6} | {:<30} | {:<12} | {}".format('STT', 'TEN', 'OSMnx (km)', 'HANH DONG'))
    print("-" * 70)
    
    # Diem xuat phat
    kho_lat = 10.7725
    kho_lng = 106.6980
    
    for idx, point in enumerate(check_points, 1):
        name = point['name']
        lat = point['latitude']
        lng = point['longitude']
        
        # Lay khoang cach OSMnx
        if 'osm_distance_km' in point:
            osm_km = float(point['osm_distance_km'])
        elif 'distance_km' in point:
            osm_km = float(point['distance_km'])
        else:
            osm_km = 0
        
        print("{:<6} | {:<30} | {:<12.2f} | Mo Google Maps...".format(
            idx, name[:30], osm_km))
        
        # Tao URL Google Maps Directions
        google_url = "https://www.google.com/maps/dir/{},{}/{},{}/@{},{},14z".format(
            kho_lat, kho_lng, lat, lng, lat, lng
        )
        
        # Mo trinh duyet
        webbrowser.open(google_url)
        
        print("   -> Kiem tra khoang cach tren Google Maps")
        print("   -> OSMnx tinh: {:.2f} km".format(osm_km))
        
        # Cho nguoi dung nhap khoang cach tu Google Maps
        google_km = input("   -> Nhap khoang cach tren Google Maps (km) [Enter = bo qua]: ").strip()
        
        if google_km:
            try:
                google_km = float(google_km)
                diff = abs(osm_km - google_km)
                diff_percent = (diff / google_km * 100) if google_km > 0 else 0
                
                print("   -> Chenh lech: {:.2f} km ({:.1f}%)".format(diff, diff_percent))
                
                if diff_percent < 5:
                    print("   -> Ket qua TOT (sai so < 5%)")
                elif diff_percent < 10:
                    print("   -> Ket qua CHAP NHAN DUOC (sai so < 10%)")
                else:
                    print("   -> Ket qua KEM (sai so > 10%)")
            except:
                print("   -> Bo qua")
        
        print()
        
        # Delay de khong mo qua nhieu tab
        time.sleep(1)
    
    print("\n" + "=" * 70)
    print("HOAN TAT!")
    print("=" * 70)

if __name__ == "__main__":
    check_osm_results()