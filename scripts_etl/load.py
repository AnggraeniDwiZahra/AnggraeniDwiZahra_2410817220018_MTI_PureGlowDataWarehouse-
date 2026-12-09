import pandas as pd
from sqlalchemy import create_engine

# Konfigurasi koneksi MySQL lokal (Laragon default: root tanpa password)
DB_USER = "root"
DB_PASSWORD = ""
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "dwh_pureglow"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


def load_data(clean_data):
  print(
      "======================================================================"
  )
  print(
      " [ETL - PHASE 3: LOADING] Memuat data ke Database MySQL (`dwh_pureglow`)..."
  )
  print(
      "======================================================================"
  )

  engine = create_engine(DATABASE_URL)

  try:
    # Load Tabel Dimensi
    print(" [LOAD] Menyimpan tabel Dimensi ke MySQL...")
    clean_data["dim_product"].to_sql(
        "dim_product", con=engine, if_exists="replace", index=False
    )
    clean_data["dim_customer"].to_sql(
        "dim_customer", con=engine, if_exists="replace", index=False
    )
    clean_data["dim_date"].to_sql(
        "dim_date", con=engine, if_exists="replace", index=False
    )
    clean_data["dim_sales_channel"].to_sql(
        "dim_sales_channel", con=engine, if_exists="replace", index=False
    )
    clean_data["dim_payment_method"].to_sql(
        "dim_payment_method", con=engine, if_exists="replace", index=False
    )
    clean_data["dim_return_reason"].to_sql(
        "dim_return_reason", con=engine, if_exists="replace", index=False
    )

    # Load Tabel Fakta (Galaxy Schema)
    print(" [LOAD] Menyimpan tabel Fakta ke MySQL...")
    clean_data["fact_sales"].to_sql(
        "fact_sales", con=engine, if_exists="replace", index=False
    )
    clean_data["fact_returns"].to_sql(
        "fact_returns", con=engine, if_exists="replace", index=False
    )
    clean_data["fact_reviews"].to_sql(
        "fact_reviews", con=engine, if_exists="replace", index=False
    )

    print(
        "\n [SUCCESS] SELURUH RANGKAIAN PIPELINE ETL SELESAI! Data berhasil"
        " masuk ke DWH MySQL."
    )
  except Exception as e:
    print(f"\n [ERROR] Gagal memuat data ke database MySQL: {e}")