
import pandas as pd
import pytest
from pathlib import Path
from openpyxl import load_workbook

BASE = Path(__file__).parent

transactions = pd.read_csv(BASE / "customer_transactions.csv")
rfm = pd.read_csv(BASE / "day10_customer_rfm_segments.csv")

ALLOWED_SEGMENTS = {
    "Champions",
    "Loyal Customers",
    "Potential Loyalists",
    "At Risk",
    "Hibernating",
    "Need Attention"
}


def test_transaction_dataset_has_500_rows():
    assert len(transactions) == 500


def test_dataset_has_100_customers():
    assert transactions["Customer_ID"].nunique() == 100


def test_transaction_ids_are_unique():
    assert transactions["Transaction_ID"].is_unique


def test_dataset_has_no_missing_values():
    assert transactions.isnull().sum().sum() == 0


def test_purchase_amounts_are_positive():
    assert (transactions["Purchase_Amount"] > 0).all()


def test_quantities_are_between_one_and_five():
    assert transactions["Quantity"].between(1, 5).all()


def test_six_product_categories_exist():
    assert transactions["Product_Category"].nunique() == 6


def test_rfm_contains_100_customers():
    assert len(rfm) == 100


def test_rfm_customer_ids_are_unique():
    assert rfm["Customer_ID"].is_unique


def test_recency_values_are_nonnegative():
    assert (rfm["Recency"] >= 0).all()


def test_frequency_values_are_positive():
    assert (rfm["Frequency"] >= 1).all()


def test_monetary_values_are_positive():
    assert (rfm["Monetary"] > 0).all()


def test_rfm_scores_are_between_one_and_four():
    score_columns = ["R_Score", "F_Score", "M_Score"]

    for column in score_columns:
        assert rfm[column].between(1, 4).all()


def test_all_customer_segments_are_valid():
    assert set(rfm["Customer_Segment"]).issubset(ALLOWED_SEGMENTS)


def test_all_customers_have_a_segment():
    assert rfm["Customer_Segment"].notna().all()


def test_rfm_monetary_matches_transaction_revenue():
    assert rfm["Monetary"].sum() == pytest.approx(
        transactions["Purchase_Amount"].sum(),
        abs=0.01
    )


def test_champions_segment_has_26_customers():
    assert (rfm["Customer_Segment"] == "Champions").sum() == 26


def test_segment_counts_account_for_all_customers():
    assert rfm["Customer_Segment"].value_counts().sum() == 100


def test_segment_revenue_matches_total_revenue():
    assert rfm.groupby("Customer_Segment")["Monetary"].sum().sum() == pytest.approx(
        transactions["Purchase_Amount"].sum(),
        abs=0.01
    )


def test_segmentation_dashboard_exists():
    assert (BASE / "day10_customer_segmentation_dashboard.png").exists()


def test_segment_revenue_chart_exists():
    assert (BASE / "day10_segment_revenue.png").exists()


def test_excel_report_has_five_worksheets():
    file = BASE / "day10_customer_segmentation_report.xlsx"

    assert file.exists()

    workbook = load_workbook(file, read_only=True)

    assert len(workbook.sheetnames) == 5

    workbook.close()
