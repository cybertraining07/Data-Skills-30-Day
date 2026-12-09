import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_PATH = BASE_DIR / "database" / "sales_warehouse.db"
REJECTED_PATH = BASE_DIR / "data" / "rejected_sales_data.csv"
REPORT_PATH = BASE_DIR / "reports" / "Day28_ETL_Business_Report.xlsx"


def generate_report():
    with sqlite3.connect(DATABASE_PATH) as connection:
        sales = pd.read_sql_query(
            "SELECT * FROM sales_transactions",
            connection,
        )

    rejected = pd.read_csv(REJECTED_PATH)

    sales["order_date"] = pd.to_datetime(sales["order_date"])
    sales["month"] = sales["order_date"].dt.to_period("M").astype(str)

    summary = pd.DataFrame({
        "Metric": [
            "Cleaned Transactions",
            "Rejected Transactions",
            "Total Revenue",
            "Total Profit",
            "Average Order Revenue",
            "Profit Margin (%)",
        ],
        "Value": [
            len(sales),
            len(rejected),
            sales["revenue"].sum(),
            sales["profit"].sum(),
            sales["revenue"].mean(),
            sales["profit"].sum() / sales["revenue"].sum() * 100,
        ],
    })

    regional = (
        sales.groupby("region", as_index=False)
        .agg(
            Transactions=("record_id", "count"),
            Revenue=("revenue", "sum"),
            Profit=("profit", "sum"),
        )
        .sort_values("Revenue", ascending=False)
    )

    category = (
        sales.groupby("category", as_index=False)
        .agg(
            Transactions=("record_id", "count"),
            Revenue=("revenue", "sum"),
            Profit=("profit", "sum"),
        )
        .sort_values("Revenue", ascending=False)
    )

    monthly = (
        sales.groupby("month", as_index=False)
        .agg(
            Transactions=("record_id", "count"),
            Revenue=("revenue", "sum"),
            Profit=("profit", "sum"),
        )
        .sort_values("month")
    )

    customer = (
        sales.groupby("customer_id", as_index=False)
        .agg(
            Transactions=("record_id", "count"),
            Revenue=("revenue", "sum"),
            Profit=("profit", "sum"),
        )
        .sort_values("Revenue", ascending=False)
    )

    pipeline_metrics = pd.DataFrame({
        "Pipeline Metric": [
            "Extracted Records",
            "Cleaned Records",
            "Rejected Records",
            "Duplicate Record IDs Removed",
            "Cleaned Revenue",
            "Cleaned Profit",
        ],
        "Value": [
            41,
            len(sales),
            len(rejected),
            1,
            sales["revenue"].sum(),
            sales["profit"].sum(),
        ],
    })

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(REPORT_PATH, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Executive Summary", index=False)
        regional.to_excel(writer, sheet_name="Regional Performance", index=False)
        category.to_excel(writer, sheet_name="Category Performance", index=False)
        monthly.to_excel(writer, sheet_name="Monthly Performance", index=False)
        customer.to_excel(writer, sheet_name="Customer Performance", index=False)
        rejected.to_excel(writer, sheet_name="Rejected Records", index=False)
        pipeline_metrics.to_excel(writer, sheet_name="Pipeline Metrics", index=False)

        for worksheet in writer.book.worksheets:
            worksheet.freeze_panes = "A2"
            worksheet.auto_filter.ref = worksheet.dimensions

            for column_cells in worksheet.columns:
                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )
                column_letter = column_cells[0].column_letter
                worksheet.column_dimensions[column_letter].width = min(
                    max_length + 3,
                    30,
                )

    print("EXCEL REPORT GENERATED")
    print("-" * 35)
    print(f"Report: {REPORT_PATH}")
    print(f"Worksheets: 7")
    print(f"Cleaned transactions: {len(sales)}")
    print(f"Rejected transactions: {len(rejected)}")
    print(f"Revenue: ${sales['revenue'].sum():,.2f}")
    print(f"Profit: ${sales['profit'].sum():,.2f}")


if __name__ == "__main__":
    generate_report()