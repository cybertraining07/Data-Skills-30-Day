
import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "data" / "retail_transactions.csv"
DB_PATH = BASE_DIR / "database" / "retail_analytics.db"


def load_data():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    required_columns = [
        "transaction_id",
        "customer_id",
        "product",
        "category",
        "quantity",
        "unit_price",
        "cost_per_unit",
        "transaction_date",
        "region",
    ]

    if list(df.columns) != required_columns:
        raise ValueError("Dataset columns do not match the expected schema.")

    if df.isnull().any().any():
        raise ValueError("Dataset contains missing values.")

    with sqlite3.connect(DB_PATH) as connection:
        df.to_sql(
            "retail_transactions",
            connection,
            if_exists="replace",
            index=False,
        )

        count = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM retail_transactions",
            connection,
        ).iloc[0]["total"]

        revenue = pd.read_sql_query(
            """
            SELECT SUM(quantity * unit_price) AS total_revenue
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["total_revenue"]

        profit = pd.read_sql_query(
            """
            SELECT SUM(quantity * (unit_price - cost_per_unit))
            AS total_profit
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["total_profit"]

    print("Database created successfully.")
    print(f"Database: {DB_PATH}")
    print(f"Records loaded: {count}")
    print(f"Total revenue: ${revenue:,.2f}")
    print(f"Total profit: ${profit:,.2f}")


if __name__ == "__main__":
    load_data()
