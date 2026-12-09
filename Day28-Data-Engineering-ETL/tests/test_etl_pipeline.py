import sqlite3
import sys
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BASE_DIR.parent

sys.path.insert(0, str(BASE_DIR / "src"))

from etl_pipeline import extract_data, transform_data


def test_raw_dataset_has_41_records():
    df = extract_data()
    assert len(df) == 41


def test_raw_dataset_has_required_columns():
    df = extract_data()
    assert len(df.columns) == 9


def test_cleaned_dataset_has_36_records():
    cleaned, rejected = transform_data(extract_data())
    assert len(cleaned) == 36


def test_rejected_dataset_has_4_records():
    cleaned, rejected = transform_data(extract_data())
    assert len(rejected) == 4


def test_cleaned_data_has_no_missing_values():
    cleaned, rejected = transform_data(extract_data())
    assert not cleaned.isna().any().any()


def test_cleaned_data_has_unique_record_ids():
    cleaned, rejected = transform_data(extract_data())
    assert cleaned["record_id"].is_unique


def test_cleaned_quantities_are_positive():
    cleaned, rejected = transform_data(extract_data())
    assert (cleaned["quantity"] > 0).all()


def test_cleaned_prices_are_positive():
    cleaned, rejected = transform_data(extract_data())
    assert (cleaned["unit_price"] > 0).all()


def test_cleaned_profit_is_non_negative():
    cleaned, rejected = transform_data(extract_data())
    assert (cleaned["profit"] >= 0).all()


def test_revenue_calculation():
    cleaned, rejected = transform_data(extract_data())
    expected = cleaned["quantity"] * cleaned["unit_price"]
    pd.testing.assert_series_equal(
        cleaned["revenue"],
        expected,
        check_names=False,
    )


def test_profit_calculation():
    cleaned, rejected = transform_data(extract_data())
    expected = (
        cleaned["quantity"]
        * (cleaned["unit_price"] - cleaned["cost_per_unit"])
    )
    pd.testing.assert_series_equal(
        cleaned["profit"],
        expected,
        check_names=False,
    )


def test_sqlite_database_has_36_records():
    database = BASE_DIR / "database" / "sales_warehouse.db"

    with sqlite3.connect(database) as connection:
        count = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM sales_transactions",
            connection,
        ).iloc[0, 0]

    assert count == 36


def test_database_revenue_is_16060():
    database = BASE_DIR / "database" / "sales_warehouse.db"

    with sqlite3.connect(database) as connection:
        revenue = pd.read_sql_query(
            "SELECT SUM(revenue) AS total FROM sales_transactions",
            connection,
        ).iloc[0, 0]

    assert revenue == 16060.0


def test_excel_report_exists():
    report = BASE_DIR / "reports" / "Day28_ETL_Business_Report.xlsx"
    assert report.exists()


def test_excel_report_has_seven_sheets():
    report = BASE_DIR / "reports" / "Day28_ETL_Business_Report.xlsx"

    workbook = pd.ExcelFile(report)
    assert len(workbook.sheet_names) == 7


def test_rejected_csv_has_four_records():
    rejected_file = BASE_DIR / "data" / "rejected_sales_data.csv"
    rejected = pd.read_csv(rejected_file)

    assert len(rejected) == 4