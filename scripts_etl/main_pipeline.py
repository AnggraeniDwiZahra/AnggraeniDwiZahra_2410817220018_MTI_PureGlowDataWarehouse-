import time
from scripts_etl.extract import extract_data
from scripts_etl.load import load_data
from scripts_etl.transform import transform_data


def validate_clean_data(clean_data):
  print("\n=== VALIDASI RINGKAS DATA WAREHOUSE (CLEAN DATA) ===")
  for tbl_name, df in clean_data.items():
    print(f"- {tbl_name}: {len(df)} baris")

  if "fact_sales" in clean_data and not clean_data["fact_sales"].empty:
    fs = clean_data["fact_sales"]
    print("\n--- Agregat Utama fact_sales ---")
    for col in [
        "quantity",
        "gross_sales_idr",
        "discount_idr",
        "net_sales_idr",
        "total_cost_idr",
        "net_profit_idr",
    ]:
      if col in fs.columns:
        print(f"  {col}: {fs[col].sum():,.2f}")

  if "fact_returns" in clean_data and not clean_data["fact_returns"].empty:
    fr = clean_data["fact_returns"]
    print("\n--- Agregat Utama fact_returns ---")
    if "quantity_returned" in fr.columns:
      print(f"  quantity_returned: {fr['quantity_returned'].sum():,.2f}")

  if "fact_reviews" in clean_data and not clean_data["fact_reviews"].empty:
    fv = clean_data["fact_reviews"]
    print("\n--- Agregat Utama fact_reviews ---")
    if "rating" in fv.columns:
      print(f"  rata-rata rating: {fv['rating'].mean():.2f}")


if __name__ == "__main__":
  print(
      "\nMENJALANKAN FULL PIPELINE ETL (EXTRACT, TRANSFORM, LOAD) PT"
      " PUREGLOW...\n"
  )
  t0 = time.perf_counter()

  # 1. Ekstraksi
  raw_data = extract_data()
  t1 = time.perf_counter()

  # 2. Transformasi
  clean_data = transform_data(raw_data)
  t2 = time.perf_counter()

  # 3. Loading ke MySQL
  load_data(clean_data)
  t3 = time.perf_counter()

  # 4. Validasi ringkas jumlah baris & agregat metrik
  validate_clean_data(clean_data)

  print("\n=== DURASI EKSEKUSI PIPELINE ===")
  print(f"- Tahap Extract    : {t1 - t0:.2f} detik")
  print(f"- Tahap Transform  : {t2 - t1:.2f} detik")
  print(f"- Tahap Load       : {t3 - t2:.2f} detik")
  print(f"- Total Keseluruhan: {t3 - t0:.2f} detik")
  print("\nPIPELINE SELESAI DIJALANKAN!\n")