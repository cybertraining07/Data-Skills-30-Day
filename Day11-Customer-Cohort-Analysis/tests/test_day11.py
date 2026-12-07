
import pandas as pd
import pytest
from pathlib import Path
from openpyxl import load_workbook

from day11_cohort import (
    load_transactions,
    assign_cohort,
    calculate_cohort_index,
    create_cohort_table,
    create_retention_matrix,
    create_cohort_summary,
)

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "outputs"


@pytest.fixture
def sample_transactions():
    return pd.DataFrame({
        "order_id": ["O1", "O2", "O3", "O4", "O5"],
        "customer_id": ["C1", "C1", "C2", "C3", "C3"],
        "order_date": pd.to_datetime([
            "2025-01-05",
            "2025-02-10",
            "2025-01-15",
            "2025-02-05",
            "2025-03-05",
        ]),
        "revenue": [100, 150, 200, 120, 180],
    })


def test_load_transactions():
    df = load_transactions()
    assert not df.empty
    assert "customer_id" in df.columns
    assert df["customer_id"].nunique() == 1000


def test_assign_cohort(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    assert "cohort_month" in result.columns
    assert result.loc[result["customer_id"] == "C1", "cohort_month"].nunique() == 1


def test_calculate_cohort_index(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    assert "cohort_index" in result.columns
    assert result["cohort_index"].min() == 0


def test_cohort_table_counts_unique_customers(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)

    january = pd.Period("2025-01", freq="M")
    february = pd.Period("2025-02", freq="M")

    assert table.loc[january, 0] == 2
    assert table.loc[january, 1] == 1
    assert table.loc[february, 0] == 1


def test_retention_matrix(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)
    retention = create_retention_matrix(table)

    january = pd.Period("2025-01", freq="M")
    assert retention.loc[january, 0] == 100
    assert retention.loc[january, 1] == 50


def test_retention_values_are_valid(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)
    retention = create_retention_matrix(table)

    values = retention.stack().dropna()
    assert (values >= 0).all()
    assert (values <= 100).all()


def test_cohort_summary(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)
    retention = create_retention_matrix(table)
    summary = create_cohort_summary(table, retention)

    assert not summary.empty
    assert len(summary) == len(table)


def test_generated_outputs_exist():
    expected_files = [
        "cohort_transactions.csv",
        "cohort_table.csv",
        "retention_matrix.csv",
        "cohort_summary.csv",
        "retention_heatmap.png",
        "retention_trends.png",
        "cohort_sizes.png",
        "revenue_by_category.png",
        "Day11_Customer_Cohort_Report.xlsx",
    ]

    for filename in expected_files:
        assert (OUTPUT_DIR / filename).exists(), f"Missing output: {filename}"


def test_excel_report_sheets():
    report = OUTPUT_DIR / "Day11_Customer_Cohort_Report.xlsx"
    workbook = load_workbook(report, read_only=False)

    expected_sheets = [
        "Executive Summary",
        "Cohort Retention",
        "Cohort Customers",
        "Revenue Analysis",
        "Monthly Trends",
    ]

    assert workbook.sheetnames == expected_sheets
    workbook.close()


def test_excel_contains_charts():
    report = OUTPUT_DIR / "Day11_Customer_Cohort_Report.xlsx"
    workbook = load_workbook(report)

    assert len(workbook["Revenue Analysis"]._charts) >= 1
    assert len(workbook["Monthly Trends"]._charts) >= 1

    workbook.close()


def test_month_zero_retention_is_100(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)
    retention = create_retention_matrix(table)

    assert (retention[0].dropna() == 100).all()

def test_order_ids_are_unique():
    df = load_transactions()
    assert df["order_id"].is_unique


def test_cohort_month_assignment(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    c1 = result[result["customer_id"] == "C1"]
    assert (c1["cohort_month"] == pd.Period("2025-01", freq="M")).all()


def test_cohort_index_sequence(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    c1 = result[result["customer_id"] == "C1"]
    assert c1["cohort_index"].tolist() == [0, 1]


def test_summary_contains_cohort_size(sample_transactions):
    result = assign_cohort(sample_transactions.copy())
    result = calculate_cohort_index(result)
    table = create_cohort_table(result)
    retention = create_retention_matrix(table)
    summary = create_cohort_summary(table, retention)

    assert "cohort_size" in summary.columns
    assert summary.loc[pd.Period("2025-01", freq="M"), "cohort_size"] == 2


def test_saved_retention_matrix_month_zero():
    retention = pd.read_csv(
        OUTPUT_DIR / "retention_matrix.csv",
        index_col=0,
    )
    assert (retention.iloc[:, 0] == 100).all()
