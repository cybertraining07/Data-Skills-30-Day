import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BASE_DIR.parent

sys.path.insert(0, str(BASE_DIR / "src"))

from pipeline_orchestrator import extract_data, transform_data
from monitoring_dashboard import generate_dashboard


def test_raw_dataset_has_20_records():
    assert len(extract_data()) == 20


def test_raw_dataset_has_9_columns():
    assert len(extract_data().columns) == 9


def test_cleaned_dataset_has_20_records():
    cleaned, rejected = transform_data(extract_data())
    assert len(cleaned) == 20


def test_rejected_dataset_has_zero_records():
    cleaned, rejected = transform_data(extract_data())
    assert len(rejected) == 0


def test_cleaned_data_has_no_missing_values():
    cleaned, rejected = transform_data(extract_data())
    assert not cleaned.isna().any().any()


def test_cleaned_record_ids_are_unique():
    cleaned, rejected = transform_data(extract_data())
    assert cleaned["record_id"].is_unique


def test_all_quantities_are_positive():
    cleaned, rejected = transform_data(extract_data())
    assert (cleaned["quantity"] > 0).all()


def test_all_unit_prices_are_positive():
    cleaned, rejected = transform_data(extract_data())
    assert (cleaned["unit_price"] > 0).all()


def test_revenue_calculation():
    cleaned, rejected = transform_data(extract_data())
    expected = cleaned["quantity"] * cleaned["unit_price"]
    assert abs(cleaned["revenue"].sum() - expected.sum()) < 0.01


def test_profit_calculation():
    cleaned, rejected = transform_data(extract_data())
    expected = cleaned["quantity"] * (
        cleaned["unit_price"] - cleaned["cost_per_unit"]
    )
    assert abs(cleaned["profit"].sum() - expected.sum()) < 0.01


def test_total_revenue_is_10620():
    cleaned, rejected = transform_data(extract_data())
    assert cleaned["revenue"].sum() == 10620


def test_total_profit_is_3961():
    cleaned, rejected = transform_data(extract_data())
    assert cleaned["profit"].sum() == 3961


def test_pipeline_summary_exists():
    summary = BASE_DIR / "reports" / "latest_run_summary.json"
    assert summary.exists()


def test_pipeline_status_is_success():
    summary = BASE_DIR / "reports" / "latest_run_summary.json"
    data = json.loads(summary.read_text(encoding="utf-8"))
    assert data["status"] == "SUCCESS"


def test_run_history_has_two_records():
    history = BASE_DIR / "reports" / "pipeline_run_history.csv"
    data = pd.read_csv(history)
    assert len(data) == 2


def test_all_pipeline_runs_succeeded():
    history = BASE_DIR / "reports" / "pipeline_run_history.csv"
    data = pd.read_csv(history)
    assert (data["status"] == "SUCCESS").all()


def test_sqlite_database_has_20_records():
    database = BASE_DIR / "database" / "pipeline_warehouse.db"

    with sqlite3.connect(database) as connection:
        count = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM sales_transactions",
            connection,
        ).iloc[0, 0]

    assert count == 20


def test_dashboard_exists():
    dashboard = BASE_DIR / "reports" / "pipeline_monitoring_dashboard.html"
    assert dashboard.exists()


def test_dashboard_contains_success_rate():
    dashboard = BASE_DIR / "reports" / "pipeline_monitoring_dashboard.html"
    content = dashboard.read_text(encoding="utf-8")
    assert "100.0%" in content


def test_dashboard_contains_execution_history():
    dashboard = BASE_DIR / "reports" / "pipeline_monitoring_dashboard.html"
    content = dashboard.read_text(encoding="utf-8")
    assert "Pipeline Execution History" in content


def test_pipeline_log_exists():
    log = BASE_DIR / "logs" / "pipeline_orchestrator.log"
    assert log.exists()