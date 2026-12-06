
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Load datasets
transactions = pd.read_csv("customer_transactions.csv")
rfm = pd.read_csv("day10_customer_rfm_segments.csv")

transactions["Transaction_Date"] = pd.to_datetime(
    transactions["Transaction_Date"]
)

# 1. Executive Summary
executive_summary = pd.DataFrame({
    "KPI": [
        "Total Transactions",
        "Total Customers",
        "Total Revenue",
        "Average Transaction Value",
        "Average Revenue per Customer",
        "Champions",
        "At Risk Customers",
        "Hibernating Customers"
    ],
    "Value": [
        len(transactions),
        rfm["Customer_ID"].nunique(),
        round(transactions["Purchase_Amount"].sum(), 2),
        round(transactions["Purchase_Amount"].mean(), 2),
        round(rfm["Monetary"].mean(), 2),
        (rfm["Customer_Segment"] == "Champions").sum(),
        (rfm["Customer_Segment"] == "At Risk").sum(),
        (rfm["Customer_Segment"] == "Hibernating").sum()
    ]
})

# 2. Customer RFM Analysis
customer_rfm = rfm.sort_values(
    by="RFM_Score",
    ascending=False
)

# 3. Segment Summary
segment_summary = (
    rfm.groupby("Customer_Segment")
    .agg(
        Customers=("Customer_ID", "count"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Average_Monetary=("Monetary", "mean"),
        Total_Revenue=("Monetary", "sum")
    )
    .reset_index()
)

segment_summary = segment_summary.round(2)

# 4. Product Category Analysis
category_summary = (
    transactions.groupby("Product_Category")
    .agg(
        Transactions=("Transaction_ID", "count"),
        Units_Sold=("Quantity", "sum"),
        Revenue=("Purchase_Amount", "sum"),
        Average_Purchase=("Purchase_Amount", "mean")
    )
    .reset_index()
    .sort_values("Revenue", ascending=False)
    .round(2)
)

# 5. Monthly Revenue
transactions["Month"] = (
    transactions["Transaction_Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_revenue = (
    transactions.groupby("Month")
    .agg(
        Transactions=("Transaction_ID", "count"),
        Revenue=("Purchase_Amount", "sum")
    )
    .reset_index()
    .round(2)
)

# Export workbook
output_file = "day10_customer_segmentation_report.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    executive_summary.to_excel(
        writer,
        sheet_name="Executive Summary",
        index=False
    )

    customer_rfm.to_excel(
        writer,
        sheet_name="Customer RFM",
        index=False
    )

    segment_summary.to_excel(
        writer,
        sheet_name="Segment Summary",
        index=False
    )

    category_summary.to_excel(
        writer,
        sheet_name="Product Categories",
        index=False
    )

    monthly_revenue.to_excel(
        writer,
        sheet_name="Monthly Revenue",
        index=False
    )

# Format workbook
workbook = load_workbook(output_file)

for worksheet in workbook.worksheets:

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    for cell in worksheet[1]:

        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )

    for column_cells in worksheet.columns:

        max_length = max(
            len(str(cell.value or ""))
            for cell in column_cells
        )

        column_letter = get_column_letter(
            column_cells[0].column
        )

        worksheet.column_dimensions[
            column_letter
        ].width = min(max_length + 3, 35)

workbook.save(output_file)

print("=" * 60)
print("DAY 10 EXCEL CUSTOMER SEGMENTATION REPORT")
print("=" * 60)

print(f"Workbook: {output_file}")
print(f"Worksheets: {len(workbook.sheetnames)}")

for sheet in workbook.sheetnames:
    print(f"- {sheet}")

print()
print("Excel report generated successfully.")
