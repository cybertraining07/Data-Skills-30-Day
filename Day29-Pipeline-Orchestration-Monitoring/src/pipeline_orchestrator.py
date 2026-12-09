import json
import logging
import sqlite3
import time
from datetime import datetime
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_PATH = BASE_DIR / "data" / "pipeline_sales_data.csv"
CLEAN_PATH = BASE_DIR / "data" / "processed_sales_data.csv"
REJECTED_PATH = BASE_DIR / "data" / "rejected_sales_data.csv"
DATABASE_PATH = BASE_DIR / "database" / "pipeline_warehouse.db"
LOG_PATH = BASE_DIR / "logs" / "pipeline_orchestrator.log"
METRICS_PATH = BASE_DIR / "reports" / "pipeline_run_history.csv"
SUMMARY_PATH = BASE_DIR / "reports" / "latest_run_summary.json"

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
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True,
    )


def extract_data():
    logging.info("Starting extraction.")

    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {RAW_PATH}")

    data = pd.read_csv(RAW_PATH)

    if list(data.columns) != REQUIRED_COLUMNS:
        raise ValueError("Dataset columns do not match the required schema.")

    logging.info("Extracted %s records.", len(data))
    return data


def transform_data(data):
    logging.info("Starting transformation.")

    cleaned = data.copy()

    for column in ["quantity", "unit_price", "cost_per_unit"]:
        cleaned[column] = pd.to_numeric(
            cleaned[column],
            errors="coerce",
        )

    cleaned["order_date"] = pd.to_datetime(
        cleaned["order_date"],
        errors="coerce",
    )

    invalid_mask = (
        cleaned[REQUIRED_COLUMNS].isna().any(axis=1)
        | cleaned["record_id"].duplicated(keep="first")
        | (cleaned["quantity"] <= 0)
        | (cleaned["unit_price"] <= 0)
        | (cleaned["cost_per_unit"] < 0)
        | (cleaned["cost_per_unit"] > cleaned["unit_price"])
    )

    rejected = cleaned.loc[invalid_mask].copy()
    cleaned = cleaned.loc[~invalid_mask].copy()

    rejected["rejection_reason"] = "Invalid, incomplete, or duplicate record"

    cleaned["revenue"] = (
        cleaned["quantity"] * cleaned["unit_price"]
    )

    cleaned["profit"] = (
        cleaned["quantity"]
        * (cleaned["unit_price"] - cleaned["cost_per_unit"])
    )

    cleaned["order_date"] = cleaned["order_date"].dt.strftime("%Y-%m-%d")

    logging.info(
        "Transformation completed. Cleaned: %s; rejected: %s.",
        len(cleaned),
        len(rejected),
    )

    return cleaned, rejected


def load_data(cleaned, rejected):
    logging.info("Starting data loading.")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as connection:
        cleaned.to_sql(
            "sales_transactions",
            connection,
            if_exists="replace",
            index=False,
        )

    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False)
    rejected.to_csv(REJECTED_PATH, index=False)

    logging.info("Database and CSV files updated successfully.")


def save_run_metrics(metrics):
    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)

    new_record = pd.DataFrame([metrics])

    if METRICS_PATH.exists():
        history = pd.read_csv(METRICS_PATH)
        history = pd.concat(
            [history, new_record],
            ignore_index=True,
        )
    else:
        history = new_record

    history.to_csv(METRICS_PATH, index=False)

    with open(SUMMARY_PATH, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)


def run_pipeline():
    configure_logging()

    start_time = time.perf_counter()
    started_at = datetime.now().isoformat(timespec="seconds")

    metrics = {
        "run_started": started_at,
        "status": "FAILED",
        "extracted_records": 0,
        "cleaned_records": 0,
        "rejected_records": 0,
        "total_revenue": 0.0,
        "total_profit": 0.0,
        "duration_seconds": 0.0,
        "error": "",
    }

    logging.info("PIPELINE EXECUTION STARTED.")

    try:
        raw_data = extract_data()
        metrics["extracted_records"] = len(raw_data)

        cleaned, rejected = transform_data(raw_data)

        metrics["cleaned_records"] = len(cleaned)
        metrics["rejected_records"] = len(rejected)
        metrics["total_revenue"] = round(
            float(cleaned["revenue"].sum()), 2
        )
        metrics["total_profit"] = round(
            float(cleaned["profit"].sum()), 2
        )

        load_data(cleaned, rejected)

        metrics["status"] = "SUCCESS"
        logging.info("PIPELINE EXECUTION COMPLETED SUCCESSFULLY.")

    except Exception as error:
        metrics["error"] = str(error)
        logging.exception("PIPELINE EXECUTION FAILED.")
        raise

    finally:
        metrics["duration_seconds"] = round(
            time.perf_counter() - start_time, 4
        )

        save_run_metrics(metrics)

    print("\nPIPELINE EXECUTION SUMMARY")
    print("-" * 40)
    print(f"Status: {metrics['status']}")
    print(f"Extracted records: {metrics['extracted_records']}")
    print(f"Cleaned records: {metrics['cleaned_records']}")
    print(f"Rejected records: {metrics['rejected_records']}")
    print(f"Total revenue: ${metrics['total_revenue']:,.2f}")
    print(f"Total profit: ${metrics['total_profit']:,.2f}")
    print(f"Execution time: {metrics['duration_seconds']} seconds")
    print(f"Run history: {METRICS_PATH}")


if __name__ == "__main__":
    run_pipeline()