
"""
Day 11: Customer Cohort Analysis
Professional five-sheet Excel business intelligence report.
"""

from pathlib import Path

import pandas as pd

from openpyxl import Workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Border,
    Side,
    Alignment,
)
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as ExcelImage


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

REPORT_PATH = OUTPUT_DIR / "Day11_Customer_Cohort_Report.xlsx"

NAVY = "1F4E78"
BLUE = "4472C4"
LIGHT_BLUE = "D9EAF7"
WHITE = "FFFFFF"
GREEN = "70AD47"
LIGHT_GREEN = "E2F0D9"
GREY = "E7E6E6"


def load_data():
    """Load all datasets required for the report."""

    customers = pd.read_csv(
        DATA_DIR / "customers.csv",
        parse_dates=["signup_date"],
    )

    transactions = pd.read_csv(
        DATA_DIR / "transactions.csv",
        parse_dates=["order_date"],
    )

    retention = pd.read_csv(
        OUTPUT_DIR / "retention_matrix.csv",
        index_col=0,
    )

    cohort_table = pd.read_csv(
        OUTPUT_DIR / "cohort_table.csv",
        index_col=0,
    )

    retention.index = pd.to_datetime(retention.index)
    cohort_table.index = pd.to_datetime(cohort_table.index)

    return customers, transactions, retention, cohort_table


def style_title(ws, title, last_column):
    """Format worksheet title."""

    ws.merge_cells(
        start_row=1,
        start_column=1,
        end_row=1,
        end_column=last_column,
    )

    cell = ws.cell(row=1, column=1)
    cell.value = title
    cell.font = Font(
        name="Arial",
        size=16,
        bold=True,
        color=WHITE,
    )
    cell.fill = PatternFill(
        "solid",
        fgColor=NAVY,
    )
    cell.alignment = Alignment(
        horizontal="center",
        vertical="center",
    )

    ws.row_dimensions[1].height = 32


def style_headers(ws, row, start_col, end_col):
    """Format table headers."""

    for column in range(start_col, end_col + 1):
        cell = ws.cell(row=row, column=column)

        cell.font = Font(
            bold=True,
            color=WHITE,
        )

        cell.fill = PatternFill(
            "solid",
            fgColor=BLUE,
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )


def format_sheet(ws):
    """Apply general worksheet formatting."""

    thin_border = Border(
        bottom=Side(style="thin", color=GREY)
    )

    for row in ws.iter_rows():
        for cell in row:
            if cell.value is not None:
                cell.border = thin_border
                cell.alignment = Alignment(
                    vertical="center",
                    wrap_text=True,
                )

    # Automatically size columns.
    for column_cells in ws.columns:
        max_length = 0
        column_letter = get_column_letter(
            column_cells[0].column
        )

        for cell in column_cells:
            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value)),
                )

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 3, 14),
            32,
        )

    ws.sheet_view.showGridLines = False


def create_executive_summary(
    wb,
    customers,
    transactions,
    retention,
):
    """Create executive summary worksheet."""

    ws = wb.active
    ws.title = "Executive Summary"

    style_title(ws, "CUSTOMER COHORT ANALYSIS - EXECUTIVE SUMMARY", 4)

    total_customers = customers["customer_id"].nunique()
    total_orders = transactions["order_id"].nunique()
    total_revenue = transactions["revenue"].sum()
    average_order_value = transactions["revenue"].mean()

    repeat_customers = (
        transactions.groupby("customer_id")["order_id"]
        .nunique()
        .gt(1)
        .sum()
    )

    repeat_rate = repeat_customers / total_customers

    metrics = [
        ["Business Metric", "Value", "Description"],
        ["Total Customers", total_customers, "Unique registered customers"],
        ["Total Orders", total_orders, "Unique transactions"],
        ["Total Revenue", total_revenue, "Total sales revenue"],
        ["Average Order Value", average_order_value, "Average revenue per order"],
        ["Repeat Customers", int(repeat_customers), "Customers with multiple orders"],
        ["Repeat Customer Rate", repeat_rate, "Share of customers with multiple orders"],
        ["Average Month 1 Retention",
         retention[1].mean() if 1 in retention.columns else None,
         "Average across cohorts with Month 1 observations"],
    ]

    for row in metrics:
        ws.append(row)

    style_headers(ws, 3, 1, 3)

    for row in range(4, 11):
        ws.cell(row, 2).fill = PatternFill(
            "solid",
            fgColor=LIGHT_BLUE,
        )

    for row in [6, 7]:
        ws.cell(row, 2).number_format = '$#,##0.00'

    ws["B9"].number_format = "0.00%"
    ws["B10"].number_format = "0.00%"

    ws["A13"] = "REPORTING PERIOD"
    ws["A13"].font = Font(bold=True, color=NAVY)

    ws["B13"] = (
        f"{transactions['order_date'].min():%Y-%m-%d} "
        f"to {transactions['order_date'].max():%Y-%m-%d}"
    )

    image_path = OUTPUT_DIR / "retention_heatmap.png"

    if image_path.exists():
        image = ExcelImage(str(image_path))
        image.width = 650
        image.height = 400
        ws.add_image(image, "E3")

    ws.freeze_panes = "A4"

    return ws


def create_retention_sheet(wb, retention):
    """Create retention percentage worksheet."""

    ws = wb.create_sheet("Cohort Retention")

    headers = [
        "Cohort Month",
        *[f"Month {int(col)}" for col in retention.columns],
    ]

    style_title(ws, "MONTHLY CUSTOMER RETENTION (%)", len(headers))

    ws.append([])
    ws.append(headers)
    style_headers(ws, 3, 1, len(headers))

    for cohort, row in retention.iterrows():
        ws.append([
            cohort.strftime("%B %Y"),
            *[
                None if pd.isna(value) else float(value) / 100
                for value in row
            ],
        ])

    last_row = ws.max_row
    last_col = ws.max_column

    for row in range(4, last_row + 1):
        for col in range(2, last_col + 1):
            ws.cell(row, col).number_format = "0.00%"

    if last_row >= 4 and last_col >= 2:
        ws.conditional_formatting.add(
            f"B4:{get_column_letter(last_col)}{last_row}",
            ColorScaleRule(
                start_type="min",
                start_color="F8696B",
                mid_type="percentile",
                mid_value=50,
                mid_color="FFEB84",
                end_type="max",
                end_color="63BE7B",
            ),
        )

    ws.freeze_panes = "B4"
    ws.auto_filter.ref = f"A3:{get_column_letter(last_col)}{last_row}"

    return ws


def create_customer_sheet(wb, cohort_table):
    """Create monthly cohort customer counts."""

    ws = wb.create_sheet("Cohort Customers")

    headers = [
        "Cohort Month",
        *[f"Month {int(col)}" for col in cohort_table.columns],
    ]

    style_title(ws, "COHORT ACTIVE CUSTOMER COUNTS", len(headers))

    ws.append([])
    ws.append(headers)
    style_headers(ws, 3, 1, len(headers))

    for cohort, row in cohort_table.iterrows():
        ws.append([
            cohort.strftime("%B %Y"),
            *[
                int(value)
                for value in row
            ],
        ])

    ws.freeze_panes = "B4"
    ws.auto_filter.ref = (
        f"A3:{get_column_letter(ws.max_column)}{ws.max_row}"
    )

    return ws


def create_revenue_sheet(wb, transactions):
    """Create product category revenue analysis."""

    ws = wb.create_sheet("Revenue Analysis")

    revenue = (
        transactions.groupby("product_category")
        .agg(
            total_revenue=("revenue", "sum"),
            total_orders=("order_id", "nunique"),
            units_sold=("quantity", "sum"),
        )
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )

    style_title(ws, "REVENUE BY PRODUCT CATEGORY", 4)

    ws.append([])
    ws.append([
        "Product Category",
        "Total Revenue",
        "Total Orders",
        "Units Sold",
    ])

    style_headers(ws, 3, 1, 4)

    for row in revenue.itertuples(index=False):
        ws.append([
            row.product_category,
            float(row.total_revenue),
            int(row.total_orders),
            int(row.units_sold),
        ])

    for row in range(4, ws.max_row + 1):
        ws.cell(row, 2).number_format = '$#,##0.00'

    chart = BarChart()
    chart.title = "Revenue by Product Category"
    chart.y_axis.title = "Revenue ($)"
    chart.x_axis.title = "Product Category"
    chart.height = 9
    chart.width = 17

    data = Reference(
        ws,
        min_col=2,
        min_row=3,
        max_row=ws.max_row,
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=4,
        max_row=ws.max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "F3")

    ws.freeze_panes = "A4"
    ws.auto_filter.ref = f"A3:D{ws.max_row}"

    return ws


def create_monthly_trends(wb, transactions):
    """Create monthly revenue and transaction analysis."""

    ws = wb.create_sheet("Monthly Trends")

    monthly = (
        transactions.assign(
            month=transactions["order_date"].dt.to_period("M")
        )
        .groupby("month")
        .agg(
            total_revenue=("revenue", "sum"),
            total_orders=("order_id", "nunique"),
            unique_customers=("customer_id", "nunique"),
            average_order_value=("revenue", "mean"),
        )
        .reset_index()
    )

    style_title(ws, "MONTHLY BUSINESS PERFORMANCE", 5)

    ws.append([])
    ws.append([
        "Month",
        "Total Revenue",
        "Total Orders",
        "Unique Customers",
        "Average Order Value",
    ])

    style_headers(ws, 3, 1, 5)

    for row in monthly.itertuples(index=False):
        ws.append([
            str(row.month),
            float(row.total_revenue),
            int(row.total_orders),
            int(row.unique_customers),
            float(row.average_order_value),
        ])

    for row in range(4, ws.max_row + 1):
        ws.cell(row, 2).number_format = '$#,##0.00'
        ws.cell(row, 5).number_format = '$#,##0.00'

    chart = LineChart()
    chart.title = "Monthly Revenue Trend"
    chart.y_axis.title = "Revenue ($)"
    chart.x_axis.title = "Month"
    chart.height = 9
    chart.width = 18

    data = Reference(
        ws,
        min_col=2,
        min_row=3,
        max_row=ws.max_row,
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=4,
        max_row=ws.max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "G3")

    ws.freeze_panes = "A4"
    ws.auto_filter.ref = f"A3:E{ws.max_row}"

    return ws


def main():
    """Build and save the Excel report."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 11: EXCEL BUSINESS INTELLIGENCE REPORT")
    print("=" * 65)

    customers, transactions, retention, cohort_table = load_data()

    wb = Workbook()

    create_executive_summary(
        wb,
        customers,
        transactions,
        retention,
    )

    create_retention_sheet(wb, retention)
    create_customer_sheet(wb, cohort_table)
    create_revenue_sheet(wb, transactions)
    create_monthly_trends(wb, transactions)

    for ws in wb.worksheets:
        format_sheet(ws)

    wb.save(REPORT_PATH)

    # Verify workbook can be reopened.
    check = Workbook()
    from openpyxl import load_workbook

    check = load_workbook(REPORT_PATH, read_only=False)

    expected_sheets = [
        "Executive Summary",
        "Cohort Retention",
        "Cohort Customers",
        "Revenue Analysis",
        "Monthly Trends",
    ]

    print("\nWORKBOOK VERIFICATION")

    for sheet in expected_sheets:
        assert sheet in check.sheetnames
        print(f"Verified: {sheet}")

    assert len(check.sheetnames) == 5

    print(f"\nWorkbook saved: {REPORT_PATH}")
    print(f"Total worksheets: {len(check.sheetnames)}")
    print("\nEXCEL REPORT GENERATED SUCCESSFULLY")


if __name__ == "__main__":
    main()
