
from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

from day15_analysis import (
    load_sales_data,
    calculate_kpis,
    yearly_performance,
    regional_performance,
    category_performance,
    segment_performance,
)


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "retail_business_performance.csv"
CHARTS_DIR = BASE_DIR / "charts"
REPORTS_DIR = BASE_DIR / "reports"

HTML_REPORT = REPORTS_DIR / "Day15_Executive_Storytelling_Report.html"
EXCEL_REPORT = REPORTS_DIR / "Day15_Business_Performance_Report.xlsx"

EXPECTED_SHEETS = [
    "Executive Summary",
    "Yearly Performance",
    "Monthly Performance",
    "Regional Performance",
    "Category Performance",
    "Product Performance",
    "Customer Segments",
    "Discount Analysis",
    "Transactions",
]

EXPECTED_CHARTS = [
    "yearly_revenue.png",
    "monthly_revenue_profit.png",
    "regional_revenue.png",
    "category_revenue_share.png",
    "customer_segment_revenue.png",
    "discount_profit_margin.png",
    "interactive_revenue_trend.html",
]


@pytest.fixture(scope="module")
def sales_data():
    return load_sales_data(DATA_FILE)


def test_dataset_exists():
    assert DATA_FILE.exists()


def test_dataset_has_5000_records(sales_data):
    assert len(sales_data) == 5000


def test_dataset_has_15_columns(sales_data):
    assert len(sales_data.columns) == 15


def test_dataset_has_required_columns(sales_data):
    required = {
        "Order_ID",
        "Order_Date",
        "Year",
        "Month",
        "Region",
        "Category",
        "Product",
        "Segment",
        "Sales_Channel",
        "Quantity",
        "Unit_Price",
        "Discount",
        "Sales",
        "Cost",
        "Profit",
    }

    assert required.issubset(set(sales_data.columns))


def test_dataset_has_no_missing_values(sales_data):
    assert sales_data.isnull().sum().sum() == 0


def test_order_ids_are_unique(sales_data):
    assert sales_data["Order_ID"].is_unique


def test_sales_and_profit_are_positive(sales_data):
    assert (sales_data["Sales"] > 0).all()
    assert (sales_data["Profit"] > 0).all()


def test_dataset_date_range(sales_data):
    dates = pd.to_datetime(sales_data["Order_Date"])

    assert dates.min() == pd.Timestamp("2024-01-01")
    assert dates.max() == pd.Timestamp("2026-12-31")


def test_kpi_calculations(sales_data):
    kpis = calculate_kpis(sales_data)

    assert kpis["Total Revenue"] == pytest.approx(8153088.43, abs=0.02)
    assert kpis["Total Profit"] == pytest.approx(3116089.84, abs=0.02)
    assert kpis["Total Orders"] == 5000
    assert kpis["Profit Margin"] == pytest.approx(38.22, abs=0.02)


def test_yearly_revenue_reconciles(sales_data):
    yearly = yearly_performance(sales_data)

    assert yearly["Sales"].sum() == pytest.approx(
        sales_data["Sales"].sum()
    )


def test_regional_revenue_reconciles(sales_data):
    regional = regional_performance(sales_data)

    assert regional["Sales"].sum() == pytest.approx(
        sales_data["Sales"].sum()
    )


def test_category_revenue_reconciles(sales_data):
    categories = category_performance(sales_data)

    assert categories["Sales"].sum() == pytest.approx(
        sales_data["Sales"].sum()
    )


def test_segment_revenue_reconciles(sales_data):
    segments = segment_performance(sales_data)

    assert segments["Sales"].sum() == pytest.approx(
        sales_data["Sales"].sum()
    )


@pytest.mark.parametrize("filename", EXPECTED_CHARTS)
def test_visualization_files_exist(filename):
    file_path = CHARTS_DIR / filename

    assert file_path.exists()
    assert file_path.stat().st_size > 0


def test_html_report_exists():
    assert HTML_REPORT.exists()
    assert HTML_REPORT.stat().st_size > 0


def test_html_report_contains_business_content():
    content = HTML_REPORT.read_text(encoding="utf-8")

    assert "Executive" in content
    assert "Revenue" in content
    assert "Profit" in content
    assert "Technology" in content


def test_excel_report_exists():
    assert EXCEL_REPORT.exists()
    assert EXCEL_REPORT.stat().st_size > 0


def test_excel_has_all_expected_worksheets():
    workbook = load_workbook(EXCEL_REPORT, read_only=False)

    try:
        assert workbook.sheetnames == EXPECTED_SHEETS
    finally:
        workbook.close()


def test_excel_contains_seven_charts():
    workbook = load_workbook(EXCEL_REPORT, read_only=False)

    try:
        chart_count = sum(
            len(worksheet._charts)
            for worksheet in workbook.worksheets
        )

        assert chart_count == 7
    finally:
        workbook.close()


def test_excel_contains_5000_transactions():
    workbook = load_workbook(EXCEL_REPORT, read_only=True)

    try:
        worksheet = workbook["Transactions"]

        assert worksheet.max_row == 5003
        assert worksheet.max_column == 15
    finally:
        workbook.close()
