
from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

from day14_analysis import (
    load_sales_data,
    calculate_kpis,
    monthly_performance,
    regional_performance,
    category_performance,
    product_performance,
    segment_performance,
    channel_performance,
    daily_performance,
    generate_business_insights,
)


@pytest.fixture
def sales_df():
    return load_sales_data()


# -----------------------------
# DATASET TESTS
# -----------------------------

def test_dataset_has_3000_records(sales_df):
    assert len(sales_df) == 3000


def test_dataset_has_13_columns(sales_df):
    assert len(sales_df.columns) == 13


def test_order_ids_are_unique(sales_df):
    assert sales_df["Order_ID"].is_unique


def test_no_missing_values(sales_df):
    assert sales_df.isna().sum().sum() == 0


def test_order_dates_are_datetime(sales_df):
    assert pd.api.types.is_datetime64_any_dtype(sales_df["Order_Date"])


def test_sales_are_positive(sales_df):
    assert (sales_df["Sales"] > 0).all()


def test_profit_is_positive(sales_df):
    assert (sales_df["Profit"] > 0).all()


def test_quantity_is_positive(sales_df):
    assert (sales_df["Quantity"] > 0).all()


def test_discounts_are_between_zero_and_25_percent(sales_df):
    assert sales_df["Discount"].between(0, 0.25).all()


def test_dataset_is_sorted_by_date(sales_df):
    assert sales_df["Order_Date"].is_monotonic_increasing


# -----------------------------
# KPI TESTS
# -----------------------------

def test_total_sales_matches_dataset(sales_df):
    kpis = calculate_kpis(sales_df)
    assert kpis["total_sales"] == pytest.approx(sales_df["Sales"].sum())


def test_total_profit_matches_dataset(sales_df):
    kpis = calculate_kpis(sales_df)
    assert kpis["total_profit"] == pytest.approx(sales_df["Profit"].sum())


def test_total_orders_matches_dataset(sales_df):
    kpis = calculate_kpis(sales_df)
    assert kpis["total_orders"] == 3000


def test_total_quantity_matches_dataset(sales_df):
    kpis = calculate_kpis(sales_df)
    assert kpis["total_quantity"] == int(sales_df["Quantity"].sum())


def test_average_order_value_is_correct(sales_df):
    kpis = calculate_kpis(sales_df)
    expected = sales_df["Sales"].sum() / sales_df["Order_ID"].nunique()
    assert kpis["average_order_value"] == pytest.approx(expected)


def test_profit_margin_is_correct(sales_df):
    kpis = calculate_kpis(sales_df)
    expected = sales_df["Profit"].sum() / sales_df["Sales"].sum() * 100
    assert kpis["profit_margin"] == pytest.approx(expected)


def test_empty_dataframe_kpis():
    empty_df = pd.DataFrame(
        columns=["Order_ID", "Sales", "Profit", "Quantity"]
    )
    kpis = calculate_kpis(empty_df)

    assert kpis["total_sales"] == 0
    assert kpis["total_profit"] == 0
    assert kpis["total_orders"] == 0
    assert kpis["profit_margin"] == 0


# -----------------------------
# PERFORMANCE ANALYSIS TESTS
# -----------------------------

def test_monthly_performance_has_24_months(sales_df):
    result = monthly_performance(sales_df)
    assert len(result) == 24


def test_monthly_performance_has_required_columns(sales_df):
    result = monthly_performance(sales_df)
    assert {"Month", "Sales", "Profit", "Orders", "Quantity"}.issubset(
        result.columns
    )


def test_regional_performance_has_five_regions(sales_df):
    result = regional_performance(sales_df)
    assert len(result) == 5


def test_regional_sales_are_descending(sales_df):
    result = regional_performance(sales_df)
    assert result["Sales"].is_monotonic_decreasing


def test_category_performance_has_four_categories(sales_df):
    result = category_performance(sales_df)
    assert len(result) == 4


def test_category_margins_are_valid(sales_df):
    result = category_performance(sales_df)
    assert result["Profit_Margin"].between(0, 100).all()


def test_product_performance_contains_products(sales_df):
    result = product_performance(sales_df)
    assert len(result) > 0
    assert {"Product", "Sales", "Profit"}.issubset(result.columns)


def test_segment_performance_has_three_segments(sales_df):
    result = segment_performance(sales_df)
    assert len(result) == 3


def test_channel_performance_has_three_channels(sales_df):
    result = channel_performance(sales_df)
    assert len(result) == 3


def test_daily_performance_contains_dates(sales_df):
    result = daily_performance(sales_df)
    assert "Order_Date" in result.columns
    assert len(result) > 0


def test_monthly_sales_reconcile_with_total(sales_df):
    result = monthly_performance(sales_df)
    assert result["Sales"].sum() == pytest.approx(sales_df["Sales"].sum())


def test_regional_sales_reconcile_with_total(sales_df):
    result = regional_performance(sales_df)
    assert result["Sales"].sum() == pytest.approx(sales_df["Sales"].sum())


# -----------------------------
# BUSINESS INSIGHT TESTS
# -----------------------------

def test_business_insights_are_generated(sales_df):
    insights = generate_business_insights(sales_df)
    assert len(insights) >= 6


def test_business_insights_include_total_revenue(sales_df):
    insights = generate_business_insights(sales_df)
    assert any("Total revenue" in item for item in insights)


def test_business_insights_include_top_region(sales_df):
    insights = generate_business_insights(sales_df)
    assert any("Top region" in item for item in insights)


def test_empty_dataframe_returns_empty_insight():
    empty_df = pd.DataFrame()
    insights = generate_business_insights(empty_df)
    assert insights == ["No transactions match the selected filters."]


# -----------------------------
# EXCEL REPORT TESTS
# -----------------------------

def test_excel_report_exists():
    path = Path("outputs/Day14_Business_Intelligence_Report.xlsx")
    assert path.exists()


def test_excel_report_has_eight_sheets():
    path = Path("outputs/Day14_Business_Intelligence_Report.xlsx")
    workbook = load_workbook(path, read_only=False)

    assert len(workbook.sheetnames) == 8


@pytest.mark.parametrize(
    "sheet_name",
    [
        "Executive Summary",
        "Monthly Performance",
        "Regional Performance",
        "Category Performance",
        "Product Performance",
        "Customer Segments",
        "Sales Channels",
        "Transactions",
    ],
)
def test_excel_report_contains_expected_sheet(sheet_name):
    path = Path("outputs/Day14_Business_Intelligence_Report.xlsx")
    workbook = load_workbook(path, read_only=True)

    assert sheet_name in workbook.sheetnames
    workbook.close()


def test_excel_report_has_revenue_chart():
    path = Path("outputs/Day14_Business_Intelligence_Report.xlsx")
    workbook = load_workbook(path)

    summary = workbook["Executive Summary"]
    assert len(summary._charts) >= 2
    workbook.close()


def test_excel_transaction_sheet_has_3000_records():
    path = Path("outputs/Day14_Business_Intelligence_Report.xlsx")
    workbook = load_workbook(path, read_only=True)

    worksheet = workbook["Transactions"]
    assert worksheet.max_row == 3001
    workbook.close()
