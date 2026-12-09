import os
import pandas as pd

# Menentukan path absolut folder dataset
DATA_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "dataset")
)


def extract_data():
  print(
      "======================================================================"
  )
  print(" [ETL - PHASE 1: EXTRACTION] Membaca data mentah dari direktori lokal...")
  print(
      "======================================================================"
  )

  # 1. Dataset Internal E-Commerce D2C (Format Excel)
  customers_df = pd.read_excel(os.path.join(DATA_DIR, "Customers.xlsx"))
  orders_df = pd.read_excel(os.path.join(DATA_DIR, "Orders.xlsx"))
  order_items_df = pd.read_excel(os.path.join(DATA_DIR, "Order_Items.xlsx"))
  products_df = pd.read_excel(os.path.join(DATA_DIR, "Products.xlsx"))
  returns_df = pd.read_excel(os.path.join(DATA_DIR, "Returns.xlsx"))
  reviews_df = pd.read_excel(os.path.join(DATA_DIR, "Reviews.xlsx"))

  # 2. Dataset Eksternal Sephora (Format CSV)
  product_info_df = pd.read_csv(
      os.path.join(DATA_DIR, "product_info.csv"), low_memory=False
  )

  # 3. Dataset Eksternal Zenodo / Marsherly (Format Excel - Kuesioner & Pekerjaan)
  marsherly_df = pd.read_excel(
      os.path.join(DATA_DIR, "DATA MARSHERLY LOVESENZIA.xlsx"),
      sheet_name="Form Responses 1",
  )

  print(
      " [SUCCESS] Semua file dataset internal & eksternal berhasil diekstrak!\n"
  )

  return {
      "customers": customers_df,
      "orders": orders_df,
      "order_items": order_items_df,
      "products": products_df,
      "returns": returns_df,
      "reviews": reviews_df,
      "product_info": product_info_df,
      "marsherly": marsherly_df,
  }