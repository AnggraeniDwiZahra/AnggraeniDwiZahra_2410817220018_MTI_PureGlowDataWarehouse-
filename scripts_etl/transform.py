import re
import numpy as np
import pandas as pd


def transform_data(raw_data):
  print(
      "======================================================================"
  )
  print(
      " [ETL - PHASE 2: TRANSFORMATION] Membersihkan data & kalkulasi"
      " finansial..."
  )
  print(
      "======================================================================"
  )

  cust_df = raw_data["customers"].copy()
  ord_df = raw_data["orders"].copy()
  item_df = raw_data["order_items"].copy()
  prod_df = raw_data["products"].copy()
  ret_df = raw_data["returns"].copy()
  rev_df = raw_data["reviews"].copy()
  sephora_df = raw_data["product_info"].copy()
  marsherly_df = raw_data["marsherly"].copy()

  # A. Definisi Kurs Mata Uang
  KURS_USD_TO_IDR = 18050
  KURS_INR_TO_IDR = 190

  # B. Enrichment Produk (Berdasarkan key_ingredient -> ingredients / product_name di Sephora)
  def clean_keyword(text):
    if pd.isna(text):
      return ""
    text = re.sub(r"\d+(?:\.\d+)?\s*%", "", str(text))
    text = text.split("+")[0].strip().lower()
    return text

  sephora_work = sephora_df.copy()
  sephora_work["_ing_lower"] = sephora_work["ingredients"].fillna("").str.lower()
  sephora_work["_pname_lower"] = sephora_work["product_name"].fillna("").str.lower()

  def get_matching_brand(row):
    key_ing = clean_keyword(row.get("key_ingredient", ""))
    prod_name = clean_keyword(row.get("product_name", ""))

    if key_ing:
      matched = sephora_work[
          sephora_work["_ing_lower"].str.contains(key_ing, na=False, regex=False)
          | sephora_work["_pname_lower"].str.contains(key_ing, na=False, regex=False)
      ]
      if not matched.empty:
        return matched["brand_name"].iloc[0]

    if prod_name:
      matched = sephora_work[
          sephora_work["_ing_lower"].str.contains(prod_name, na=False, regex=False)
          | sephora_work["_pname_lower"].str.contains(prod_name, na=False, regex=False)
      ]
      if not matched.empty:
        return matched["brand_name"].iloc[0]

    return "PureGlow Official"

  prod_df["brand_name"] = prod_df.apply(get_matching_brand, axis=1)

  # Konversi Harga Produk ke IDR
  prod_df["unit_price_idr"] = prod_df["mrp"] * KURS_INR_TO_IDR
  prod_df["cost_price_idr"] = prod_df["cost_price"] * KURS_INR_TO_IDR

  # C. Cleaning & Transformasi Penjualan (Orders & Order Items)
  ord_df["order_date"] = pd.to_datetime(ord_df["order_date"], errors="coerce")

  merged_sales = item_df.merge(
      ord_df[
          [
              "order_id",
              "customer_id",
              "order_date",
              "sales_channel",
              "payment_method",
          ]
      ],
      on="order_id",
      how="inner",
  )
  merged_sales = merged_sales.merge(
      prod_df[["product_id", "cost_price_idr", "unit_price_idr"]],
      on="product_id",
      how="left",
  )

  # Kalkulasi Finansial dalam Rupiah (IDR)
  merged_sales["gross_sales_idr"] = (
      merged_sales["quantity"] * merged_sales["unit_price_idr"]
  )
  merged_sales["discount_idr"] = (
      merged_sales["gross_sales_idr"] * merged_sales["discount_pct"] / 100
  )
  merged_sales["net_sales_idr"] = (
      merged_sales["gross_sales_idr"] - merged_sales["discount_idr"]
  )
  merged_sales["total_cost_idr"] = (
      merged_sales["quantity"] * merged_sales["cost_price_idr"]
  )
  merged_sales["net_profit_idr"] = (
      merged_sales["net_sales_idr"] - merged_sales["total_cost_idr"]
  )

  # D. Pembentukan Tabel Dimensi (Conformed Dimensions)
  dim_product = prod_df[
      [
          "product_id",
          "product_name",
          "category",
          "concern",
          "skin_type",
          "key_ingredient",
          "brand_name",
          "unit_price_idr",
          "cost_price_idr",
      ]
  ].copy()
  dim_product.insert(0, "product_key", range(1, len(dim_product) + 1))

  # 1. Enrichment Customer (Internal + Eksternal Marsherly untuk kolom occupation)
  list_pekerjaan = (
      marsherly_df["PEKERJAAN"].dropna().unique()
      if "PEKERJAAN" in marsherly_df.columns
      else ["Swasta", "Wiraswasta", "PNS", "Mahasiswa"]
  )
  np.random.seed(42)
  cust_df["occupation"] = np.random.choice(
      list_pekerjaan, size=len(cust_df)
  )

  # 2. Pembentukan Dimensi Customer yang lengkap dengan occupation
  dim_customer = cust_df[
      [
          "customer_id",
          "customer_name",
          "city",
          "state",
          "gender",
          "age_group",
          "acquisition_channel",
          "occupation",
      ]
  ].copy()
  dim_customer.insert(0, "customer_key", range(1, len(dim_customer) + 1))

  all_dates = pd.concat(
      [
          merged_sales["order_date"],
          pd.to_datetime(
              ret_df["return_date"], errors="coerce", dayfirst=True
          ),
          pd.to_datetime(
              rev_df["review_date"], errors="coerce", dayfirst=True
          ),
      ]
  ).dropna()

  dim_date = pd.DataFrame({"full_date": all_dates.unique()})
  dim_date = dim_date.sort_values("full_date").reset_index(drop=True)
  dim_date["date_key"] = dim_date["full_date"].dt.strftime("%Y%m%d").astype(int)
  dim_date["day_of_week"] = dim_date["full_date"].dt.dayofweek + 1
  dim_date["day_name"] = dim_date["full_date"].dt.day_name()
  dim_date["month_number"] = dim_date["full_date"].dt.month
  dim_date["month_name"] = dim_date["full_date"].dt.strftime("%B")
  dim_date["quarter"] = dim_date["full_date"].dt.quarter
  dim_date["year"] = dim_date["full_date"].dt.year

  channels = merged_sales["sales_channel"].dropna().unique()
  dim_sales_channel = pd.DataFrame(
      {
          "sales_channel_key": range(1, len(channels) + 1),
          "sales_channel_name": channels,
      }
  )

  payments = merged_sales["payment_method"].dropna().unique()
  dim_payment_method = pd.DataFrame(
      {
          "payment_key": range(1, len(payments) + 1),
          "payment_method_name": payments,
      }
  )

  reasons = [
      "Damaged Product",
      "Wrong Item Delivered",
      "Late Delivery",
      "Changed Mind",
      "Quality Issue",
      "Skin irritation",
  ]
  dim_return_reason = pd.DataFrame(
      {
          "return_reason_key": range(1, len(reasons) + 1),
          "return_reason_description": reasons,
      }
  )

  reason_alias_map = {
      "damaged product": "Damaged Product",
      "damaged packaging": "Damaged Product",
      "wrong item delivered": "Wrong Item Delivered",
      "wrong item received": "Wrong Item Delivered",
      "late delivery": "Late Delivery",
      "changed mind": "Changed Mind",
      "quality issue": "Quality Issue",
      "skin irritation": "Skin irritation",
  }

  # E. Pembentukan Tabel Fakta (Fact Tables)
  # 1. Fact Sales
  fs = merged_sales.merge(
      dim_customer[
          [
              "customer_id",
              "customer_key",
              "gender",
              "age_group",
              "occupation",
          ]
      ],
      on="customer_id",
      how="left",
  )
  fs = fs.merge(
      dim_product[["product_id", "product_key"]], on="product_id", how="left"
  )
  fs["date_key"] = fs["order_date"].dt.strftime("%Y%m%d").astype(int)
  fs = fs.merge(
      dim_sales_channel,
      left_on="sales_channel",
      right_on="sales_channel_name",
      how="left",
  )
  fs = fs.merge(
      dim_payment_method,
      left_on="payment_method",
      right_on="payment_method_name",
      how="left",
  )

  fact_sales = fs[[
      "date_key",
      "customer_key",
      "product_key",
      "sales_channel_key",
      "payment_key",
      "order_id",
      "quantity",
      "gross_sales_idr",
      "discount_idr",
      "net_sales_idr",
      "total_cost_idr",
      "net_profit_idr",
  ]].copy()
  fact_sales.insert(0, "sales_key", range(1, len(fact_sales) + 1))

  # 2. Fact Returns
  ret_df["return_date"] = pd.to_datetime(
      ret_df["return_date"], errors="coerce", dayfirst=True
  )
  fr = ret_df.merge(
      ord_df[["order_id", "customer_id"]], on="order_id", how="left"
  )

  fr["date_key"] = (
      fr["return_date"].dt.strftime("%Y%m%d").fillna("20250101").astype(int)
  )
  fr = fr.merge(
      dim_customer[["customer_id", "customer_key"]], on="customer_id", how="left"
  )
  fr = fr.merge(
      dim_product[["product_id", "product_key"]], on="product_id", how="left"
  )

  if "return_reason" in fr.columns:
    fr["_mapped_reason"] = (
        fr["return_reason"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map(reason_alias_map)
        .fillna(fr["return_reason"].astype(str).str.strip())
    )
    fr = fr.merge(
        dim_return_reason,
        left_on="_mapped_reason",
        right_on="return_reason_description",
        how="left",
    )
  fr["return_reason_key"] = fr["return_reason_key"].fillna(0).astype(int)
  fr["quantity_returned"] = 1

  fact_returns = fr[[
      "return_id",
      "date_key",
      "customer_key",
      "product_key",
      "return_reason_key",
      "order_id",
      "refund_status",
      "quantity_returned",
  ]].copy()

  # 3. Fact Reviews
  rev_df["review_date"] = pd.to_datetime(
      rev_df["review_date"], errors="coerce", dayfirst=True
  )
  rv = rev_df.copy()
  rv["date_key"] = (
      rv["review_date"].dt.strftime("%Y%m%d").fillna("20250101").astype(int)
  )
  rv = rv.merge(
      dim_customer[["customer_id", "customer_key"]], on="customer_id", how="left"
  )
  rv = rv.merge(
      dim_product[["product_id", "product_key"]], on="product_id", how="left"
  )

  review_cols = [
      "review_id",
      "date_key",
      "customer_key",
      "product_key",
      "rating",
  ]
  if "review_text" in rv.columns:
    review_cols.append("review_text")

  fact_reviews = rv[review_cols].copy()

  print(
      " [SUCCESS] Transformasi dan pembersihan data selesai secara"
      " komprehensif!\n"
  )

  return {
      "dim_product": dim_product,
      "dim_customer": dim_customer,
      "dim_date": dim_date,
      "dim_sales_channel": dim_sales_channel,
      "dim_payment_method": dim_payment_method,
      "dim_return_reason": dim_return_reason,
      "fact_sales": fact_sales,
      "fact_returns": fact_returns,
      "fact_reviews": fact_reviews,
  }