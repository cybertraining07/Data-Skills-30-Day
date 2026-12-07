
from pathlib import Path

import pandas as pd

from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter


DATA_FILE = Path("data/retail_business_performance.csv")
OUTPUT_DIR = Path("reports")
OUTPUT_FILE = OUTPUT_DIR / "Day15_Business_Performance_Report.xlsx"

NAVY = "183153"
BLUE = "2874A6"
LIGHT_BLUE = "D9EAF7"
LIGHT_GREY = "F2F4F7"
WHITE = "FFFFFF"
DARK = "263238"
GREEN = "D9EAD3"

CURRENCY_FORMAT = '$#,##0.00'
NUMBER_FORMAT = '#,##0'
PERCENT_FORMAT = '0.00%'


def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])

    if df.empty:
        raise ValueError("Dataset is empty.")

    return df


def calculate_reports(df):
    total_revenue = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()
    total_quantity = df["Quantity"].sum()

    kpis = {
        "Total Revenue": total_revenue,
        "Total Profit": total_profit,
        "Total Orders": total_orders,
        "Total Quantity": total_quantity,
        "Average Order Value": total_revenue / total_orders,
        "Profit Margin": total_profit / total_revenue,
        "Average Discount": df["Discount"].mean(),
    }

    yearly = (
        df.groupby("Year")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )
    yearly["Profit Margin"] = yearly["Profit"] / yearly["Revenue"]

    monthly = (
        df.groupby(pd.Grouper(key="Order_Date", freq="MS"))
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )
    monthly["Profit Margin"] = monthly["Profit"] / monthly["Revenue"]

    regional = (
        df.groupby("Region")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    regional["Profit Margin"] = regional["Profit"] / regional["Revenue"]

    category = (
        df.groupby("Category")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    category["Revenue Share"] = category["Revenue"] / total_revenue
    category["Profit Margin"] = category["Profit"] / category["Revenue"]

    products = (
        df.groupby("Product")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    products["Profit Margin"] = products["Profit"] / products["Revenue"]

    segments = (
        df.groupby("Segment")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    segments["Revenue Share"] = segments["Revenue"] / total_revenue
    segments["Profit Margin"] = segments["Profit"] / segments["Revenue"]

    discount = (
        df.groupby("Discount")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
        .sort_values("Discount")
    )
    discount["Profit Margin"] = discount["Profit"] / discount["Revenue"]

    transactions = df.copy()
    transactions["Order_Date"] = pd.to_datetime(
        transactions["Order_Date"]
    ).dt.to_pydatetime()

    return {
        "kpis": kpis,
        "yearly": yearly,
        "monthly": monthly,
        "regional": regional,
        "category": category,
        "products": products,
        "segments": segments,
        "discount": discount,
        "transactions": transactions,
    }


def style_title(ws, title, last_column=6):
    ws.merge_cells(
        start_row=1,
        start_column=1,
        end_row=1,
        end_column=last_column,
    )

    cell = ws.cell(row=1, column=1, value=title)
    cell.font = Font(name="Arial", size=18, bold=True, color=WHITE)
    cell.fill = PatternFill("solid", fgColor=NAVY)
    cell.alignment = Alignment(horizontal="center", vertical="center")

    ws.row_dimensions[1].height = 35


def write_dataframe(ws, df, start_row=3, start_col=1, table_name=None):
    headers = list(df.columns)

    for column_index, header in enumerate(headers, start=start_col):
        cell = ws.cell(
            row=start_row,
            column=column_index,
            value=header,
        )
        cell.font = Font(bold=True, color=WHITE)
        cell.fill = PatternFill("solid", fgColor=BLUE)
        cell.alignment = Alignment(horizontal="center")

    for row_index, values in enumerate(
        df.itertuples(index=False, name=None),
        start=start_row + 1,
    ):
        for column_index, value in enumerate(values, start=start_col):
            if pd.isna(value):
                value = None
            elif hasattr(value, "to_pydatetime"):
                value = value.to_pydatetime()
            elif hasattr(value, "item"):
                value = value.item()

            ws.cell(
                row=row_index,
                column=column_index,
                value=value,
            )

    last_row = start_row + len(df)
    last_col = start_col + len(headers) - 1

    ws.freeze_panes = f"{get_column_letter(start_col)}{start_row + 1}"

    if table_name and len(df) > 0:
        reference = (
            f"{get_column_letter(start_col)}{start_row}:"
            f"{get_column_letter(last_col)}{last_row}"
        )

        table = Table(displayName=table_name, ref=reference)

        table.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium2",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False,
        )

        ws.add_table(table)

    ws.auto_filter.ref = (
        f"{get_column_letter(start_col)}{start_row}:"
        f"{get_column_letter(last_col)}{last_row}"
    )


def format_columns(ws, df, start_row=3, start_col=1):
    for column_index, column_name in enumerate(
        df.columns,
        start=start_col,
    ):
        letter = get_column_letter(column_index)

        ws.column_dimensions[letter].width = max(
            14,
            min(len(str(column_name)) + 5, 24),
        )

        for row_index in range(
            start_row + 1,
            start_row + len(df) + 1,
        ):
            cell = ws.cell(row=row_index, column=column_index)

            if column_name in [
                "Revenue", "Profit", "Sales", "Cost", "Unit_Price"
            ]:
                cell.number_format = CURRENCY_FORMAT

            elif column_name in [
                "Profit Margin", "Revenue Share", "Discount"
            ]:
                cell.number_format = PERCENT_FORMAT

            elif column_name in [
                "Orders", "Quantity", "Year"
            ]:
                cell.number_format = NUMBER_FORMAT

            elif column_name == "Order_Date":
                cell.number_format = "yyyy-mm-dd"


def add_bar_chart(ws, title, data_column, category_column, anchor):
    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = title
    chart.y_axis.title = "Revenue ($)"
    chart.x_axis.title = "Category"
    chart.height = 8
    chart.width = 15

    data = Reference(
        ws,
        min_col=data_column,
        min_row=3,
        max_row=ws.max_row,
    )

    categories = Reference(
        ws,
        min_col=category_column,
        min_row=4,
        max_row=ws.max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    chart.legend = None

    ws.add_chart(chart, anchor)


def add_line_chart(ws, title, data_column, category_column, anchor):
    chart = LineChart()
    chart.title = title
    chart.style = 13
    chart.y_axis.title = "Revenue ($)"
    chart.x_axis.title = "Month"
    chart.height = 8
    chart.width = 17
    chart.legend = None

    data = Reference(
        ws,
        min_col=data_column,
        min_row=3,
        max_row=ws.max_row,
    )

    categories = Reference(
        ws,
        min_col=category_column,
        min_row=4,
        max_row=ws.max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, anchor)


def create_executive_summary(wb, reports):
    ws = wb["Executive Summary"]

    style_title(
        ws,
        "RETAIL BUSINESS PERFORMANCE - EXECUTIVE SUMMARY",
        6,
    )

    ws["A3"] = "KEY PERFORMANCE INDICATORS"
    ws["A3"].font = Font(bold=True, size=13, color=NAVY)

    kpis = reports["kpis"]

    kpi_rows = [
        ("Total Revenue", kpis["Total Revenue"], CURRENCY_FORMAT),
        ("Total Profit", kpis["Total Profit"], CURRENCY_FORMAT),
        ("Total Orders", kpis["Total Orders"], NUMBER_FORMAT),
        ("Total Quantity", kpis["Total Quantity"], NUMBER_FORMAT),
        ("Average Order Value", kpis["Average Order Value"], CURRENCY_FORMAT),
        ("Profit Margin", kpis["Profit Margin"], PERCENT_FORMAT),
        ("Average Discount", kpis["Average Discount"], PERCENT_FORMAT),
    ]

    for row_index, (label, value, number_format) in enumerate(
        kpi_rows,
        start=5,
    ):
        label_cell = ws.cell(row=row_index, column=1, value=label)
        value_cell = ws.cell(row=row_index, column=2, value=value)

        label_cell.font = Font(bold=True, color=NAVY)
        label_cell.fill = PatternFill("solid", fgColor=LIGHT_BLUE)

        value_cell.font = Font(bold=True, color=DARK, size=12)
        value_cell.number_format = number_format
        value_cell.fill = PatternFill("solid", fgColor=LIGHT_GREY)

    ws["D3"] = "BUSINESS HIGHLIGHTS"
    ws["D3"].font = Font(bold=True, size=13, color=NAVY)

    regional = reports["regional"]
    category = reports["category"]
    products = reports["products"]
    segments = reports["segments"]
    discount = reports["discount"]

    best_discount = discount.loc[discount["Profit Margin"].idxmax()]

    highlights = [
        ("Leading Region", regional.iloc[0]["Region"]),
        ("Leading Category", category.iloc[0]["Category"]),
        ("Top Product", products.iloc[0]["Product"]),
        ("Largest Segment", segments.iloc[0]["Segment"]),
        ("Highest Margin Discount", f"{best_discount['Discount']:.0%}"),
    ]

    for row_index, (label, value) in enumerate(highlights, start=5):
        ws.cell(row=row_index, column=4, value=label)
        ws.cell(row=row_index, column=5, value=value)

        ws.cell(row=row_index, column=4).font = Font(
            bold=True,
            color=NAVY,
        )
        ws.cell(row=row_index, column=4).fill = PatternFill(
            "solid",
            fgColor=LIGHT_BLUE,
        )
        ws.cell(row=row_index, column=5).fill = PatternFill(
            "solid",
            fgColor=GREEN,
        )

    ws["A15"] = "BUSINESS INTERPRETATION"
    ws["A15"].font = Font(bold=True, size=13, color=NAVY)

    insights = [
        "Technology is the leading revenue category.",
        "The South region generates the highest regional revenue.",
        "Consumer customers contribute the largest segment revenue.",
        "The 5% discount group has the highest observed profit margin.",
        "Observed discount relationships do not prove causation.",
    ]

    for index, insight in enumerate(insights, start=17):
        ws.cell(row=index, column=1, value=f"{index - 16}. {insight}")
        ws.merge_cells(
            start_row=index,
            start_column=1,
            end_row=index,
            end_column=6,
        )

    ws.column_dimensions["A"].width = 27
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 4
    ws.column_dimensions["D"].width = 29
    ws.column_dimensions["E"].width = 24
    ws.column_dimensions["F"].width = 18
    ws.freeze_panes = "A5"

    # Annual revenue chart
    yearly_ws = wb["Yearly Performance"]

    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Annual Revenue"
    chart.y_axis.title = "Revenue ($)"
    chart.x_axis.title = "Year"
    chart.height = 8
    chart.width = 15

    data = Reference(
        yearly_ws,
        min_col=2,
        min_row=3,
        max_row=yearly_ws.max_row,
    )

    categories = Reference(
        yearly_ws,
        min_col=1,
        min_row=4,
        max_row=yearly_ws.max_row,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    chart.legend = None

    ws.add_chart(chart, "A25")

    # Category revenue pie chart
    category_ws = wb["Category Performance"]

    pie = PieChart()
    pie.title = "Revenue Share by Category"
    pie.height = 8
    pie.width = 12

    pie_data = Reference(
        category_ws,
        min_col=2,
        min_row=3,
        max_row=category_ws.max_row,
    )

    pie_labels = Reference(
        category_ws,
        min_col=1,
        min_row=4,
        max_row=category_ws.max_row,
    )

    pie.add_data(pie_data, titles_from_data=True)
    pie.set_categories(pie_labels)

    pie.dataLabels = DataLabelList()
    pie.dataLabels.showPercent = True
    pie.dataLabels.showLeaderLines = True

    ws.add_chart(pie, "D25")


def main():
    print("\nDAY 15 EXCEL BUSINESS PERFORMANCE REPORT")
    print("=" * 55)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()
    reports = calculate_reports(df)

    wb = Workbook()

    # Create ALL worksheets before adding charts or summary content.
    expected_sheets = [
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

    wb.active = 0
    wb.active.title = expected_sheets[0]

    for sheet_name in expected_sheets[1:]:
        wb.create_sheet(title=sheet_name)

    worksheet_definitions = [
        ("Yearly Performance", "yearly", "Yearly business performance"),
        ("Monthly Performance", "monthly", "Monthly business performance"),
        ("Regional Performance", "regional", "Regional business performance"),
        ("Category Performance", "category", "Product category performance"),
        ("Product Performance", "products", "Product performance"),
        ("Customer Segments", "segments", "Customer segment performance"),
        ("Discount Analysis", "discount", "Discount and profit analysis"),
        ("Transactions", "transactions", "Original retail transactions"),
    ]

    for table_number, (sheet_name, report_key, title) in enumerate(
        worksheet_definitions,
        start=1,
    ):
        ws = wb[sheet_name]
        data = reports[report_key]

        style_title(ws, title, len(data.columns))

        write_dataframe(
            ws,
            data,
            start_row=3,
            table_name=f"Day15Table{table_number}",
        )

        format_columns(ws, data, start_row=3)

    # Create the executive summary after all detail worksheets exist.
    create_executive_summary(wb, reports)

    # Add charts to the analysis worksheets.
    add_bar_chart(
        wb["Yearly Performance"],
        "Revenue by Year",
        data_column=2,
        category_column=1,
        anchor="H3",
    )

    add_line_chart(
        wb["Monthly Performance"],
        "Monthly Revenue Trend",
        data_column=2,
        category_column=1,
        anchor="H3",
    )

    add_bar_chart(
        wb["Regional Performance"],
        "Revenue by Region",
        data_column=2,
        category_column=1,
        anchor="H3",
    )

    add_bar_chart(
        wb["Category Performance"],
        "Revenue by Category",
        data_column=2,
        category_column=1,
        anchor="H3",
    )

    add_bar_chart(
        wb["Customer Segments"],
        "Revenue by Customer Segment",
        data_column=2,
        category_column=1,
        anchor="H3",
    )

    discount_ws = wb["Discount Analysis"]
    note_row = discount_ws.max_row + 3

    discount_ws.cell(
        row=note_row,
        column=1,
        value=(
            "Note: Discount and profit margin relationships are "
            "observational and do not establish causation."
        ),
    ).font = Font(italic=True, color="9C5700")

    thin_grey = Side(style="thin", color="D9E1F2")

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False

        for row in ws.iter_rows():
            for cell in row:
                if cell.value is not None:
                    cell.border = Border(bottom=thin_grey)

                    if cell.row > 1 and cell.alignment.horizontal is None:
                        cell.alignment = Alignment(vertical="center")

    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"

    wb.save(OUTPUT_FILE)

    # Verify the saved workbook.
    verification = load_workbook(OUTPUT_FILE, read_only=False)

    if verification.sheetnames != expected_sheets:
        raise RuntimeError(
            f"Unexpected worksheets: {verification.sheetnames}"
        )

    chart_count = sum(
        len(ws._charts)
        for ws in verification.worksheets
    )

    if chart_count != 7:
        raise RuntimeError(
            f"Expected 7 charts, but found {chart_count}."
        )

    transaction_ws = verification["Transactions"]

    if transaction_ws.max_row != len(df) + 3:
        raise RuntimeError(
            "Transaction worksheet row count does not match the dataset."
        )

    print(f"Records exported: {len(df):,}")
    print(f"Worksheets created: {len(verification.sheetnames)}")
    print(f"Charts created: {chart_count}")
    print(f"Total revenue: ${reports['kpis']['Total Revenue']:,.2f}")
    print(f"Total profit: ${reports['kpis']['Total Profit']:,.2f}")
    print(f"Workbook saved: {OUTPUT_FILE}")
    print(f"Workbook size: {OUTPUT_FILE.stat().st_size:,} bytes")

    print("\nWORKSHEETS")
    for sheet in verification.sheetnames:
        print(f"- {sheet}")

    print("\nEXCEL REPORT GENERATION COMPLETE")


if __name__ == "__main__":
    main()
