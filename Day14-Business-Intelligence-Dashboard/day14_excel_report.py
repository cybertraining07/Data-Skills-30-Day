
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

from day14_analysis import (
    load_sales_data,
    calculate_kpis,
    monthly_performance,
    regional_performance,
    category_performance,
    product_performance,
    segment_performance,
    channel_performance,
    generate_business_insights,
)


OUTPUT_PATH = Path("outputs/Day14_Business_Intelligence_Report.xlsx")


def style_worksheet(ws):
    """Apply consistent formatting to a worksheet."""
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center")

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for column_cells in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            if cell.value is not None:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 3, 14), 35
        )


def add_dataframe_sheet(workbook, sheet_name, dataframe):
    """Write a DataFrame into a formatted worksheet."""
    ws = workbook.create_sheet(sheet_name)

    ws.append(list(dataframe.columns))

    for row in dataframe.itertuples(index=False, name=None):
        ws.append(list(row))

    style_worksheet(ws)
    return ws


def generate_excel_report():
    df = load_sales_data()
    kpis = calculate_kpis(df)

    workbook = Workbook()
    summary = workbook.active
    summary.title = "Executive Summary"

    # Executive summary
    summary["A1"] = "DAY 14 BUSINESS INTELLIGENCE REPORT"
    summary["A1"].font = Font(
        size=16,
        bold=True,
        color="FFFFFF",
    )
    summary["A1"].fill = PatternFill(
        fill_type="solid",
        fgColor="17365D",
    )
    summary.merge_cells("A1:C1")

    summary["A3"] = "Business KPI"
    summary["B3"] = "Value"

    kpi_rows = [
        ("Total Revenue", kpis["total_sales"]),
        ("Total Profit", kpis["total_profit"]),
        ("Total Orders", kpis["total_orders"]),
        ("Total Quantity", kpis["total_quantity"]),
        ("Average Order Value", kpis["average_order_value"]),
        ("Profit Margin (%)", kpis["profit_margin"]),
    ]

    for row in kpi_rows:
        summary.append(row)

    summary["A11"] = "Dataset Information"
    summary["A12"] = "Total Transactions"
    summary["B12"] = len(df)
    summary["A13"] = "Start Date"
    summary["B13"] = df["Order_Date"].min().strftime("%Y-%m-%d")
    summary["A14"] = "End Date"
    summary["B14"] = df["Order_Date"].max().strftime("%Y-%m-%d")

    summary["A16"] = "Automated Business Insights"

    for index, insight in enumerate(
        generate_business_insights(df), start=17
    ):
        summary.cell(row=index, column=1, value=insight)
        summary.merge_cells(
            start_row=index,
            start_column=1,
            end_row=index,
            end_column=3,
        )

    for cell in summary[3]:
        cell.fill = PatternFill(fill_type="solid", fgColor="1F4E78")
        cell.font = Font(color="FFFFFF", bold=True)

    for cell in summary["A"]:
        if cell.row in (11, 16):
            cell.font = Font(bold=True, color="17365D", size=12)

    summary.column_dimensions["A"].width = 38
    summary.column_dimensions["B"].width = 22
    summary.column_dimensions["C"].width = 22
    summary.freeze_panes = "A4"

    # Performance worksheets
    monthly_ws = add_dataframe_sheet(
        workbook,
        "Monthly Performance",
        monthly_performance(df),
    )

    regional_ws = add_dataframe_sheet(
        workbook,
        "Regional Performance",
        regional_performance(df),
    )

    category_ws = add_dataframe_sheet(
        workbook,
        "Category Performance",
        category_performance(df),
    )

    product_ws = add_dataframe_sheet(
        workbook,
        "Product Performance",
        product_performance(df),
    )

    add_dataframe_sheet(
        workbook,
        "Customer Segments",
        segment_performance(df),
    )

    add_dataframe_sheet(
        workbook,
        "Sales Channels",
        channel_performance(df),
    )

    # Raw transaction data
    transaction_ws = add_dataframe_sheet(
        workbook,
        "Transactions",
        df,
    )

    # Currency formatting for relevant worksheets
    for ws in [monthly_ws, regional_ws, category_ws, product_ws]:
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                if cell.column in (2, 3):
                    cell.number_format = '$#,##0.00'

    for row in transaction_ws.iter_rows(min_row=2):
        for cell in row:
            if cell.column in (11, 12, 13):
                cell.number_format = '$#,##0.00'
            elif cell.column == 10:
                cell.number_format = '0%'

    # Revenue chart
    revenue_chart = LineChart()
    revenue_chart.title = "Monthly Revenue Trend"
    revenue_chart.y_axis.title = "Revenue ($)"
    revenue_chart.x_axis.title = "Month"
    revenue_chart.height = 8
    revenue_chart.width = 16

    revenue_data = Reference(
        monthly_ws,
        min_col=2,
        min_row=1,
        max_row=monthly_ws.max_row,
    )
    revenue_categories = Reference(
        monthly_ws,
        min_col=1,
        min_row=2,
        max_row=monthly_ws.max_row,
    )

    revenue_chart.add_data(revenue_data, titles_from_data=True)
    revenue_chart.set_categories(revenue_categories)
    summary.add_chart(revenue_chart, "E3")

    # Regional sales chart
    regional_chart = BarChart()
    regional_chart.type = "bar"
    regional_chart.style = 10
    regional_chart.title = "Revenue by Region"
    regional_chart.x_axis.title = "Revenue ($)"
    regional_chart.y_axis.title = "Region"
    regional_chart.height = 8
    regional_chart.width = 14

    regional_data = Reference(
        regional_ws,
        min_col=2,
        min_row=1,
        max_row=regional_ws.max_row,
    )
    regional_categories = Reference(
        regional_ws,
        min_col=1,
        min_row=2,
        max_row=regional_ws.max_row,
    )

    regional_chart.add_data(regional_data, titles_from_data=True)
    regional_chart.set_categories(regional_categories)
    summary.add_chart(regional_chart, "E19")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(OUTPUT_PATH)

    print("Excel report generated successfully.")
    print(f"Output: {OUTPUT_PATH}")
    print(f"Worksheets: {len(workbook.sheetnames)}")

    for sheet_name in workbook.sheetnames:
        print(f"- {sheet_name}")


if __name__ == "__main__":
    generate_excel_report()
