
import sqlite3
import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DATA_PATH = BASE_DIR / "data" / "raw_sales_data.csv"
DATABASE_PATH = BASE_DIR / "database" / "sales_warehouse.db"
PROCESSED_PATH = BASE_DIR / "data" / "cleaned_sales_data.csv"
REJECTED_PATH = BASE_DIR / "data" / "rejected_sales_data.csv"
LOG_PATH = BASE_DIR / "logs" / "etl_pipeline.log"

REQUIRED_COLUMNS = [
    "record_id",
    "customer_id",
    "product",
    "category",
    "quantity",
    "unit_price",
    "cost_per_unit",
    "order_date",
    "region",
]


def configure_logging():
    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True,
    )


def extract_data():
    logging.info("Starting extraction.")

    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Raw dataset not found: {RAW_DATA_PATH}"
        )

    df = pd.read_csv(RAW_DATA_PATH)

    if list(df.columns) != REQUIRED_COLUMNS:
        raise ValueError("Unexpected dataset columns.")

    logging.info("Extracted %s records.", len(df))
    return df


def transform_data(df):
    original_count = len(df)
    data = df.copy()

    # Remove duplicate transaction IDs.
    data = data.drop_duplicates(
        subset=["record_id"],
        keep="first",
    )

    # Convert numeric columns safely.
    numeric_columns = [
        "quantity",
        "unit_price",
        "cost_per_unit",
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce",
        )

    # Parse dates; invalid dates become NaT.
    data["order_date"] = pd.to_datetime(
        data["order_date"],
        errors="coerce",
    )

    # Identify records with missing or invalid data.
    invalid_mask = (
        data[REQUIRED_COLUMNS].isna().any(axis=1)
        | (data["quantity"] <= 0)
        | (data["unit_price"] <= 0)
        | (data["cost_per_unit"] < 0)
        | (data["cost_per_unit"] > data["unit_price"])
    )

    rejected = data.loc[invalid_mask].copy()
    cleaned = data.loc[~invalid_mask].copy()

    # Add calculated business metrics.
    cleaned["revenue"] = (
        cleaned["quantity"] * cleaned["unit_price"]
    )

    cleaned["profit"] = (
        cleaned["quantity"]
        * (cleaned["unit_price"] - cleaned["cost_per_unit"])
    )

    cleaned["order_date"] = (
        cleaned["order_date"].dt.strftime("%Y-%m-%d")
    )

    rejected["rejection_reason"] = "Invalid or incomplete data"

    logging.info("Original records: %s", original_count)
    logging.info("Cleaned records: %s", len(cleaned))
    logging.info("Rejected records: %s", len(rejected))

    return cleaned, rejected


def load_data(cleaned, rejected):
    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with sqlite3.connect(DATABASE_PATH) as connection:
        cleaned.to_sql(
            "sales_transactions",
            connection,
            if_exists="replace",
            index=False,
        )

    cleaned.to_csv(PROCESSED_PATH, index=False)
    rejected.to_csv(REJECTED_PATH, index=False)

    logging.info("Data loaded into SQLite successfully.")


def run_pipeline():
    configure_logging()

    logging.info("ETL pipeline started.")

    raw_data = extract_data()
    cleaned_data, rejected_data = transform_data(raw_data)

    load_data(cleaned_data, rejected_data)

    total_revenue = cleaned_data["revenue"].sum()
    total_profit = cleaned_data["profit"].sum()

    print("\nETL PIPELINE COMPLETED")
    print("-" * 40)
    print(f"Extracted records: {len(raw_data)}")
    print(f"Cleaned records: {len(cleaned_data)}")
    print(f"Rejected records: {len(rejected_data)}")
    print(f"Total revenue: ${total_revenue:,.2f}")
    print(f"Total profit: ${total_profit:,.2f}")
    print(f"Database: {DATABASE_PATH}")
    print(f"Cleaned CSV: {PROCESSED_PATH}")
    print(f"Rejected CSV: {REJECTED_PATH}")
    print(f"Log file: {LOG_PATH}")


if __name__ == "__main__":
    run_pipeline()
