
import pandas as pd
import os
from openpyxl import load_workbook

def test_dataset_has_100_records():
    df = pd.read_csv("day08_sales_data.csv")
    assert len(df) == 100

def test_dataset_has_10_columns():
    df = pd.read_csv("day08_sales_data.csv")
    assert len(df.columns) == 10

def test_no_missing_values():
    df = pd.read_csv("day08_sales_data.csv")
    assert df.isnull().sum().sum() == 0

def test_no_duplicate_records():
    df = pd.read_csv("day08_sales_data.csv")
    assert df.duplicated().sum() == 0

def test_revenue_is_positive():
    df = pd.read_csv("day08_sales_data.csv")
    assert (df["Revenue"] > 0).all()

def test_six_products_exist():
    df = pd.read_csv("day08_sales_data.csv")
    assert df["Product"].nunique() == 6

def test_four_regions_exist():
    df = pd.read_csv("day08_sales_data.csv")
    assert df["Region"].nunique() == 4

def test_total_revenue():
    df = pd.read_csv("day08_sales_data.csv")
    assert round(df["Revenue"].sum(), 2) == 167705.50

def test_excel_report_exists():
    assert os.path.exists("day08_advanced_sales_report.xlsx")

def test_excel_has_seven_sheets():
    workbook = load_workbook("day08_advanced_sales_report.xlsx")
    assert len(workbook.sheetnames) == 7

def test_four_visualizations_exist():
    files = [
        "day08_product_revenue.png",
        "day08_region_revenue.png",
        "day08_sales_rep_revenue.png",
        "day08_business_dashboard.png"
    ]

    for file in files:
        assert os.path.exists(file)

def test_order_ids_are_unique():
    df = pd.read_csv("day08_sales_data.csv")
    assert df["Order_ID"].is_unique

def test_quantity_is_positive():
    df = pd.read_csv("day08_sales_data.csv")
    assert (df["Quantity"] > 0).all()
