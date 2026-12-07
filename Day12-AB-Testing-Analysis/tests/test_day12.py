
from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

from day12_analysis import (
    load_experiment_data,
    calculate_conversion_metrics,
    perform_ab_test,
    calculate_confidence_interval,
    calculate_business_impact,
)


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"


@pytest.fixture
def experiment_data():
    return load_experiment_data()


@pytest.fixture
def summary(experiment_data):
    return calculate_conversion_metrics(experiment_data)


def test_dataset_has_10000_records(experiment_data):
    assert len(experiment_data) == 10000


def test_dataset_has_required_columns(experiment_data):
    expected = {
        "visitor_id",
        "group",
        "purchased",
        "experiment_date",
    }

    assert expected.issubset(experiment_data.columns)


def test_visitor_ids_are_unique(experiment_data):
    assert experiment_data["visitor_id"].is_unique


def test_experiment_has_two_equal_groups(experiment_data):
    counts = experiment_data["group"].value_counts()

    assert counts["A"] == 5000
    assert counts["B"] == 5000


def test_purchase_values_are_binary(experiment_data):
    assert set(experiment_data["purchased"].unique()) <= {0, 1}


def test_conversion_rates_are_valid(summary):
    assert summary["conversion_rate"].between(0, 1).all()


def test_control_conversion_rate(summary):
    assert summary.loc["A", "conversion_rate"] == pytest.approx(0.0986)


def test_treatment_conversion_rate(summary):
    assert summary.loc["B", "conversion_rate"] == pytest.approx(0.1118)


def test_statistical_test_is_significant(summary):
    result = perform_ab_test(summary)

    assert result["p_value"] < 0.05
    assert result["significant"] is True


def test_z_score_is_positive(summary):
    result = perform_ab_test(summary)

    assert result["z_score"] > 0


def test_confidence_interval_is_positive(summary):
    result = calculate_confidence_interval(summary)

    assert result["ci_lower"] > 0
    assert result["ci_upper"] > result["ci_lower"]


def test_business_impact(summary):
    result = calculate_business_impact(summary)

    assert result["additional_purchases"] == 66
    assert result["absolute_lift"] == pytest.approx(0.0132)
    assert result["relative_lift"] == pytest.approx(13.3874, rel=1e-3)


def test_analysis_output_exists():
    assert (OUTPUT_DIR / "ab_test_results.csv").exists()


def test_visualization_outputs_exist():
    expected = [
        "conversion_rate_comparison.png",
        "purchase_distribution.png",
        "confidence_interval.png",
        "statistical_significance.png",
    ]

    for filename in expected:
        assert (OUTPUT_DIR / filename).exists()


def test_excel_report_has_five_sheets():
    report = OUTPUT_DIR / "Day12_AB_Testing_Report.xlsx"

    workbook = load_workbook(report, read_only=False)

    expected = {
        "Executive Summary",
        "Conversion Analysis",
        "Statistical Results",
        "Business Impact",
        "Experiment Data",
    }

    assert set(workbook.sheetnames) == expected


def test_excel_report_contains_chart():
    report = OUTPUT_DIR / "Day12_AB_Testing_Report.xlsx"

    workbook = load_workbook(report)

    chart_count = sum(
        len(sheet._charts)
        for sheet in workbook.worksheets
    )

    assert chart_count == 1
