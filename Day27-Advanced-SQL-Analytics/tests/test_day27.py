
import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "data" / "retail_transactions.csv"
DB_PATH = BASE_DIR / "database" / "retail_analytics.db"
SQL_PATH = BASE_DIR / "sql" / "advanced_queries.sql"
REPORT_PATH = BASE_DIR / "reports" / "Day27_Advanced_SQL_Analytics_Report.xlsx"


def get_connection():
    return sqlite3.connect(DB_PATH)


def test_dataset_has_30_records():
    df = pd.read_csv(CSV_PATH)
    assert len(df) == 30


def test_dataset_has_nine_columns():
    df = pd.read_csv(CSV_PATH)
    assert len(df.columns) == 9


def test_dataset_has_no_missing_values():
    df = pd.read_csv(CSV_PATH)
    assert df.isnull().sum().sum() == 0


def test_transaction_ids_are_unique():
    df = pd.read_csv(CSV_PATH)
    assert df["transaction_id"].is_unique


def test_database_has_30_records():
    with get_connection() as connection:
        count = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM retail_transactions",
            connection,
        ).iloc[0]["total"]

    assert count == 30


def test_database_revenue_is_correct():
    with get_connection() as connection:
        revenue = pd.read_sql_query(
            """
            SELECT SUM(quantity * unit_price) AS revenue
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["revenue"]

    assert revenue == 13475


def test_database_profit_is_correct():
    with get_connection() as connection:
        profit = pd.read_sql_query(
            """
            SELECT SUM(quantity * (unit_price - cost_per_unit))
            AS profit
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["profit"]

    assert profit == 4720


def test_four_regions_exist():
    with get_connection() as connection:
        count = pd.read_sql_query(
            """
            SELECT COUNT(DISTINCT region) AS total
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["total"]

    assert count == 4


def test_three_categories_exist():
    with get_connection() as connection:
        count = pd.read_sql_query(
            """
            SELECT COUNT(DISTINCT category) AS total
            FROM retail_transactions
            """,
            connection,
        ).iloc[0]["total"]

    assert count == 3


def test_sql_file_contains_ten_queries():
    statements = [
        statement.strip()
        for statement in SQL_PATH.read_text(
            encoding="utf-8"
        ).split(";")
        if statement.strip()
    ]

    assert len(statements) == 10


def test_excel_report_has_ten_worksheets():
    workbook = pd.ExcelFile(REPORT_PATH)
    assert len(workbook.sheet_names) == 10


def test_monthly_revenue_totals_match_overall_revenue():
    with get_connection() as connection:
        result = pd.read_sql_query(
            """
            SELECT SUM(monthly_revenue) AS total
            FROM (
                SELECT
                    strftime('%Y-%m', transaction_date) AS month,
                    SUM(quantity * unit_price) AS monthly_revenue
                FROM retail_transactions
                GROUP BY month
            )
            """,
            connection,
        ).iloc[0]["total"]

    assert result == 13475
