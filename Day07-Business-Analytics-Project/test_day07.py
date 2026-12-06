
import pandas as pd
from pathlib import Path


def test_raw_dataset_exists():
    assert Path("raw_sales_data.csv").exists()


def test_clean_records_exist():
    assert Path("day07_clean_records.csv").exists()


def test_review_records_exist():
    assert Path("day07_review_records.csv").exists()


def test_clean_data_has_no_missing_values():
    df = pd.read_csv("day07_clean_records.csv")
    assert not df.isna().any().any()


def test_clean_data_has_no_duplicates():
    df = pd.read_csv("day07_clean_records.csv")
    assert not df.duplicated().any()


def test_clean_quantities_are_positive():
    df = pd.read_csv("day07_clean_records.csv")
    assert (df["Quantity"] > 0).all()


def test_clean_sales_amounts_are_correct():
    df = pd.read_csv("day07_clean_records.csv")
    expected = df["Quantity"] * df["Unit_Price"]
    assert (df["Sales_Amount"] == expected).all()


def test_clean_and_review_counts():
    clean = pd.read_csv("day07_clean_records.csv")
    review = pd.read_csv("day07_review_records.csv")
    assert len(clean) == 26
    assert len(review) == 4


def test_business_revenue():
    df = pd.read_csv("day07_clean_records.csv")
    assert df["Sales_Amount"].sum() == 20675


def test_business_order_count():
    df = pd.read_csv("day07_clean_records.csv")
    assert df["Order_ID"].nunique() == 26


def test_excel_report_exists():
    assert Path("day07_business_analytics_report.xlsx").exists()


def test_dashboard_images_exist():
    images = [
        "day07_product_revenue.png",
        "day07_region_revenue.png",
        "day07_monthly_revenue.png",
        "day07_business_dashboard.png"
    ]

    for image in images:
        assert Path(image).exists()


def test_excel_report_has_six_sheets():
    from openpyxl import load_workbook

    workbook = load_workbook(
        "day07_business_analytics_report.xlsx",
        read_only=True
    )

    assert len(workbook.sheetnames) == 6
    workbook.close()
