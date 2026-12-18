import pandas as pd
import logging
from pathlib import Path

# Logging configuration
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Schema definitions since raw CSV files do not have headers
CUSTOMER_COLS = ["customer_id", "customer_name", "segment"]
ORDER_COLS = ["order_id", "order_date", "ship_date", "aging", "ship_mode", "order_priority"]
MASTER_COLS = [
    "order_id", "order_date", "product_category", "product_name",
    "sales", "quantity", "discount", "profit", "shipping_cost",
    "customer_id", "city", "state", "country", "region"
]


def clean_currency(series: pd.Series) -> pd.Series:
    """Remove '$' symbol and whitespace, then cast the data type to float."""
    return (
        series.astype(str)
        .str.replace("$", "", regex=False)
        .str.strip()
        .astype(float)
    )


def run_data_quality_checks(df_cust: pd.DataFrame, df_order: pd.DataFrame, df_master: pd.DataFrame) -> None:
    """Perform data quality validation (Data Quality Checks)."""
    logging.info("Running Data Quality Checks...")
    
    # Primary Key Uniqueness
    assert df_cust["customer_id"].is_unique, "Duplicate values found in customer_id!"
    assert df_order["order_id"].is_unique, "Duplicate values found in order_id!"
    
    # Null Checks
    assert df_cust.isna().sum().sum() == 0, "Null values found in customer_data!"
    assert df_order.isna().sum().sum() == 0, "Null values found in order_data!"
    assert df_master.isna().sum().sum() == 0, "Null values found in master_data!"
    
    # Referential Integrity Check
    missing_customers = set(df_master["customer_id"]) - set(df_cust["customer_id"])
    missing_orders = set(df_master["order_id"]) - set(df_order["order_id"])
    assert len(missing_customers) == 0, f"Customer IDs not found in customer_data: {missing_customers}"
    assert len(missing_orders) == 0, f"Order IDs not found in order_data: {missing_orders}"
    
    logging.info("All Data Quality Checks PASSED.")


def main(input_dir: str = ".", output_dir: str = "output_parquet") -> None:
    in_path = Path(input_dir)
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # 1. Ingestion (Bronze Layer)
    logging.info("Reading raw CSV files (without headers)...")
    df_cust = pd.read_csv(in_path / "customer_data.csv", names=CUSTOMER_COLS)
    df_order = pd.read_csv(in_path / "order_data.csv", names=ORDER_COLS)
    df_master = pd.read_csv(in_path / "master_data.csv", names=MASTER_COLS)

    # 2. Transformation & Cleaning (Silver Layer)
    logging.info("Cleaning currency and date data types...")
    for col in ["sales", "profit", "shipping_cost"]:
        df_master[col] = clean_currency(df_master[col])

    df_order["order_date"] = pd.to_datetime(df_order["order_date"], format="%m/%d/%Y").dt.date
    df_order["ship_date"] = pd.to_datetime(df_order["ship_date"], format="%m/%d/%Y").dt.date
    df_master["order_date"] = pd.to_datetime(df_master["order_date"], format="%m/%d/%Y").dt.date

    # 3. Validation
    run_data_quality_checks(df_cust, df_order, df_master)

    # 4. Load / Export to Parquet format
    logging.info(f"Saving transformed output to {out_path}...")
    df_cust.to_parquet(out_path / "silver_customers.parquet", index=False)
    df_order.to_parquet(out_path / "silver_orders.parquet", index=False)
    df_master.to_parquet(out_path / "silver_master.parquet", index=False)

    logging.info(
        f"ETL completed! Total rows processed: "
        f"Customers={len(df_cust)}, Orders={len(df_order)}, Master={len(df_master)}"
    )


if __name__ == "__main__":
    main()
