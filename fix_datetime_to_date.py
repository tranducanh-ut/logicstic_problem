import pandas as pd

# =========================
# TEN FILE
# =========================
INPUT_FILE = "uds-orders-with-dijkstra.csv"
OUTPUT_FILE = "uds-orders-final.csv"

# =========================
# CAC COT THOI GIAN CAN SUA
# =========================
DATE_COLUMNS = [
    "createdAt",
    "deliveredAt",
    "expectedDeliveryTime"
]

def main():
    print("=== DOC FILE CSV ===")
    df = pd.read_csv(INPUT_FILE)

    print("So dong:", len(df))

    # =========================
    # SUA DINH DANG NGAY THANG
    # =========================
    for col in DATE_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"     # dong loi / rong -> NaT
            ).dt.date
            print(f"Da xu ly cot: {col}")
        else:
            print(f"Khong tim thay cot: {col}")

    # =========================
    # GHI FILE MOI
    # =========================
    df.to_csv(OUTPUT_FILE, index=False)

    print("=== HOAN TAT ===")
    print("File output:", OUTPUT_FILE)

if __name__ == "__main__":
    main()
