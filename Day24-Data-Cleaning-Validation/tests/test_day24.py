
import sys
from pathlib import Path

import pandas as pd

# Add the Day 24 project directory to Python's import path.
PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from day24_main import load_data, validate_data


def test_dataset_has_expected_shape():
    df = load_data()
    assert df.shape == (13, 7)


def test_dataset_has_missing_values():
    df = load_data()
    assert df.isnull().sum().sum() == 2


def test_dataset_has_one_duplicate():
    df = load_data()
    assert df.duplicated().sum() == 1


def test_validation_returns_dataframe():
    report = validate_data(load_data())
    assert isinstance(report, pd.DataFrame)


def test_validation_detects_eight_issues():
    report = validate_data(load_data())
    assert len(report) == 8


def test_missing_values_are_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "missing_value").sum() == 2


def test_duplicate_record_is_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "duplicate_record").sum() == 1


def test_negative_values_are_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "negative_value").sum() == 2


def test_out_of_range_age_is_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "out_of_range").sum() == 1


def test_invalid_type_is_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "invalid_type").sum() == 1


def test_invalid_date_is_detected():
    report = validate_data(load_data())
    assert (report["issue_type"] == "invalid_date").sum() == 1


def test_report_has_required_columns():
    report = validate_data(load_data())
    expected = {
        "row_index",
        "customer_id",
        "column",
        "issue_type",
        "value",
        "message",
    }
    assert set(report.columns) == expected
