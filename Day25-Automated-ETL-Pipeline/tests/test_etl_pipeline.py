
import sqlite3
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

import etl_pipeline as etl


def test_extract_data_returns_20_records():
    df = etl.extract_data()
    assert len(df) == 20


def test_extract_data_has_required_columns():
    df = etl.extract_data()
    assert list(df.columns) == etl.REQUIRED_COLUMNS


def test_transform_data_preserves_valid_records():
    df = etl.extract_data()
    result = etl.transform_data(df)

    assert len(result) == 20
    assert result["transaction_id"].is_unique


def test_transform_data_calculates_revenue():
    df = etl.extract_data()
    result = etl.transform_data(df)

    assert "total_revenue" in result.columns
    assert result["total_revenue"].sum() == 9585.0


def test_transform_data_removes_duplicates_and_invalid_rows():
    df = pd.DataFrame([
        ["T001", "C001", "Laptop", "Electronics", 2, 850, "2026-01-05", "Ontario"],
        ["T001", "C001", "Laptop", "Electronics", 2, 850, "2026-01-05", "Ontario"],
        ["T002", "C002", "Mouse", "Accessories", -1, 25, "2026-01-06", "Ontario"],
        ["T003", "C003", "Keyboard", "Accessories", 2, 45, "invalid-date", "Ontario"],
    ], columns=etl.REQUIRED_COLUMNS)

    result = etl.transform_data(df)

    assert len(result) == 1
    assert result.iloc[0]["transaction_id"] == "T001"
    assert result.iloc[0]["total_revenue"] == 1700.0


def test_transform_data_rejects_missing_columns():
    df = pd.DataFrame({
        "transaction_id": ["T001"],
        "customer_id": ["C001"],
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        etl.transform_data(df)


def test_load_data_creates_csv_and_database(tmp_path, monkeypatch):
    df = etl.transform_data(etl.extract_data())

    processed_dir = tmp_path / "processed"
    database_dir = tmp_path / "database"

    monkeypatch.setattr(etl, "PROCESSED_DIR", processed_dir)
    monkeypatch.setattr(etl, "PROCESSED_FILE", processed_dir / "processed_sales.csv")
    monkeypatch.setattr(etl, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(etl, "DATABASE_FILE", database_dir / "retail_sales.db")

    etl.load_data(df)

    assert (processed_dir / "processed_sales.csv").exists()
    assert (database_dir / "retail_sales.db").exists()

    saved_df = pd.read_csv(processed_dir / "processed_sales.csv")
    assert len(saved_df) == 20

    with sqlite3.connect(database_dir / "retail_sales.db") as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM sales_transactions"
        ).fetchone()[0]

    assert count == 20


def test_generate_report_creates_summary(tmp_path, monkeypatch):
    df = etl.transform_data(etl.extract_data())

    report_dir = tmp_path / "reports"
    monkeypatch.setattr(etl, "REPORT_DIR", report_dir)
    monkeypatch.setattr(etl, "REPORT_FILE", report_dir / "etl_summary.txt")

    etl.generate_report(20, df)

    report = (report_dir / "etl_summary.txt").read_text(encoding="utf-8")

    assert "Extracted records: 20" in report
    assert "Processed records: 20" in report
    assert "Rejected records: 0" in report
    assert "9,585.00" in report
    assert "completed successfully" in report
