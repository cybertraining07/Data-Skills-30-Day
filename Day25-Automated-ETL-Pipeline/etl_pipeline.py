
import logging
import sqlite3
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
RAW_FILE = PROJECT_DIR / "data" / "raw" / "retail_sales.csv"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
DATABASE_DIR = PROJECT_DIR / "database"
LOG_DIR = PROJECT_DIR / "logs"
REPORT_DIR = PROJECT_DIR / "reports"

PROCESSED_FILE = PROCESSED_DIR / "processed_sales.csv"
DATABASE_FILE = DATABASE_DIR / "retail_sales.db"
REPORT_FILE = REPORT_DIR / "etl_summary.txt"
LOG_FILE = LOG_DIR / "etl_pipeline.log"

REQUIRED_COLUMNS = [
    "transaction_id",
    "customer_id",
    "product",
    "category",
    "quantity",
    "unit_price",
    "transaction_date",
    "region",
]


def configure_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        force=True,
    )


def extract_data():
    """Extract raw sales data from CSV."""
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

    df = pd.read_csv(RAW_FILE)
    logging.info("Extracted %s records", len(df))
    return df


def transform_data(df):
    """Clean, validate, and enrich the extracted dataset."""
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    df = df[REQUIRED_COLUMNS].copy()

    # Remove duplicate transaction IDs.
    df = df.drop_duplicates(subset=["transaction_id"])

    # Normalize text fields.
    text_columns = [
        "transaction_id",
        "customer_id",
        "product",
        "category",
        "region",
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert numeric fields.
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # Parse transaction dates.
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    # Remove records with invalid or missing required values.
    df = df.dropna(subset=REQUIRED_COLUMNS)

    # Enforce valid business rules.
    df = df[
        (df["quantity"] > 0)
        & (df["unit_price"] >= 0)
        & (df["transaction_id"] != "")
        & (df["customer_id"] != "")
        & (df["product"] != "")
        & (df["category"] != "")
        & (df["region"] != "")
    ].copy()

    df["quantity"] = df["quantity"].astype(int)
    df["total_revenue"] = (df["quantity"] * df["unit_price"]).round(2)

    df["transaction_date"] = (
        df["transaction_date"].dt.strftime("%Y-%m-%d")
    )

    df = df.reset_index(drop=True)

    logging.info("Transformed dataset to %s valid records", len(df))
    return df


def load_data(df):
    """Load processed data into CSV and SQLite."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(PROCESSED_FILE, index=False)

    with sqlite3.connect(DATABASE_FILE) as connection:
        df.to_sql(
            "sales_transactions",
            connection,
            if_exists="replace",
            index=False,
        )

    logging.info("Loaded %s records into CSV and SQLite", len(df))


def generate_report(raw_count, processed_df):
    """Generate an ETL execution summary."""
    processed_count = len(processed_df)
    total_revenue = processed_df["total_revenue"].sum()

    summary = [
        "DAY 25 — AUTOMATED ETL PIPELINE REPORT",
        "=" * 55,
        "",
        "PIPELINE EXECUTION",
        "-" * 55,
        f"Extracted records: {raw_count}",
        f"Processed records: {processed_count}",
        f"Rejected records: {raw_count - processed_count}",
        f"Total revenue: {total_revenue:,.2f}",
        "",
        "OUTPUT FILES",
        "-" * 55,
        f"Processed CSV: {PROCESSED_FILE}",
        f"SQLite database: {DATABASE_FILE}",
        f"Execution log: {LOG_FILE}",
        "",
        "STATUS",
        "-" * 55,
        "ETL pipeline completed successfully.",
    ]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(summary), encoding="utf-8")

    logging.info("ETL summary report generated")


def run_pipeline():
    configure_logging()
    logging.info("ETL pipeline started")

    raw_df = extract_data()
    processed_df = transform_data(raw_df)
    load_data(processed_df)
    generate_report(len(raw_df), processed_df)

    logging.info("ETL pipeline completed successfully")

    return {
        "extracted": len(raw_df),
        "processed": len(processed_df),
        "rejected": len(raw_df) - len(processed_df),
        "total_revenue": round(
            float(processed_df["total_revenue"].sum()), 2
        ),
    }


if __name__ == "__main__":
    result = run_pipeline()

    print("=" * 55)
    print("DAY 25 — AUTOMATED ETL DATA PIPELINE")
    print("=" * 55)
    for key, value in result.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    print("\nETL pipeline completed successfully.")
