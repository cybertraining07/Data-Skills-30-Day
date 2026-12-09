
from pathlib import Path

import json
import pandas as pd

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.utils import get_column_letter


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

OUTPUT_FILE = OUTPUT_DIR / "Day16_Advanced_Statistical_Analysis.xlsx"

SHEETS = {
    "Executive Summary": "summary",
    "KPI Summary": "kpis",
    "Descriptive Stats": "descriptive_statistics.csv",
    "Confidence Intervals": "confidence_intervals.csv",
    "Correlations": "correlation_analysis.csv",
    "Hypothesis Tests": "hypothesis_tests.csv",
    "Profit Outliers": "profit_outliers.csv",
    "Regional Performance": "region_performance.csv",
    "Segment Performance": "customer_segment_performance.csv",
    "Category Performance": "category_performance.csv",
}


def load_summary():
    path = OUTPUT_DIR / "statistical_analysis_summary.json"

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def style_title(ws, title, last_column=6):
    ws.merge_cells(
        start_row=1,
        start_column=1,
        end_row=1,
        end_column=last_column,
    )

    cell = ws.cell(row=1, column=1, value=title)
    cell.font = Font(
        name="Arial",
        size=16,
        bold=True,
        color="FFFFFF",
    )
    cell.fill = PatternFill(
        "solid",
        fgColor="17365D",
    )
    cell.alignment = Alignment(
        horizontal="center",
        vertical="center",
    )
    ws.row_dimensions[1].height = 30


def format_data_sheet(ws):
    ws.freeze_panes = "A4"
    ws.sheet_view.showGridLines = False

    for cell in ws[3]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            "solid",
            fgColor="4472C4",
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True,
        )

    for row in ws.iter_rows(min_row=4):
        for cell in row:
            cell.alignment = Alignment(
                vertical="center",
            )

            if isinstance(cell.value, float):
                cell.number_format = "#,##0.00"

    for column_cells in ws.columns:
        column_letter = get_column_letter(
            column_cells[0].column
        )

        max_length = max(
            len(str(cell.value))
            if cell.value is not None
            else 0
            for cell in column_cells
        )

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 3, 14),
            35,
        )


def add_dataframe_sheet(wb, sheet_name, csv_file, title):
    df = pd.read_csv(OUTPUT_DIR / csv_file)

    ws = wb.create_sheet(sheet_name)

    style_title(ws, title, len(df.columns))

    for col_num, column in enumerate(df.columns, start=1):
        ws.cell(
            row=3,
            column=col_num,
            value=column,
        )

    for row_num, row in enumerate(
        df.itertuples(index=False, name=None),
        start=4,
    ):
        for col_num, value in enumerate(row, start=1):
            if pd.isna(value):
                value = None

            if hasattr(value, "item"):
                value = value.item()

            ws.cell(
                row=row_num,
                column=col_num,
                value=value,
            )

    format_data_sheet(ws)

    if len(df) > 0 and len(df.columns) > 0:
        reference = (
            f"A3:{get_column_letter(len(df.columns))}"
            f"{len(df) + 3}"
        )

        table = Table(
            displayName=f"Table{len(wb.sheetnames)}",
            ref=reference,
        )

        table.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium2",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False,
        )

        ws.add_table(table)

    return ws


def create_kpi_sheet(wb, summary):
    ws = wb.create_sheet("KPI Summary")

    style_title(ws, "DAY 16 — BUSINESS KPI SUMMARY", 4)

    kpis = summary["business_metrics"]

    rows = [
        ("Metric", "Value", "Description"),
        ("Total Orders", summary["dataset"]["records"],
         "Number of business transactions"),
        ("Gross Revenue", kpis["gross_revenue"],
         "Revenue before discounts and returns"),
        ("Net Revenue", kpis["net_revenue"],
         "Revenue after discounts and returns"),
        ("Total Profit", kpis["total_profit"],
         "Profit after costs and marketing spend"),
        ("Average Profit per Order",
         kpis["average_profit_per_order"],
         "Mean profit across all orders"),
        ("Returned Orders", kpis["return_count"],
         "Number of returned orders"),
        ("Return Rate (%)", kpis["return_rate_percent"],
         "Percentage of returned orders"),
        ("Missing Values", summary["dataset"]["missing_values"],
         "Missing values in the dataset"),
    ]

    for row in rows:
        ws.append(row)

    for cell in ws[2]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")

    for row in ws.iter_rows(min_row=3):
        row[0].font = Font(bold=True)

    for row_number in range(4, 9):
        ws.cell(row=row_number, column=2).number_format = "$#,##0.00"

    ws["B9"].number_format = "0.00"

    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 48

    ws.freeze_panes = "A3"
    ws.sheet_view.showGridLines = False


def create_executive_summary(wb, summary):
    ws = wb.create_sheet("Executive Summary", 0)

    style_title(ws, "DAY 16 — EXECUTIVE STATISTICAL REPORT", 5)

    metrics = summary["business_metrics"]
    ci = summary["profit_confidence_interval"]
    outliers = summary["profit_outliers"]

    content = [
        ("REPORT OVERVIEW", "RESULT"),
        ("Dataset Records", summary["dataset"]["records"]),
        ("Dataset Columns", summary["dataset"]["columns"]),
        ("Missing Values", summary["dataset"]["missing_values"]),
        ("Gross Revenue", metrics["gross_revenue"]),
        ("Net Revenue", metrics["net_revenue"]),
        ("Total Profit", metrics["total_profit"]),
        ("Average Profit per Order",
         metrics["average_profit_per_order"]),
        ("Return Rate (%)", metrics["return_rate_percent"]),
        ("", ""),
        ("STATISTICAL FINDINGS", "RESULT"),
        ("Average Profit — 95% CI Lower", ci["lower_95"]),
        ("Average Profit — 95% CI Upper", ci["upper_95"]),
        ("Profit Outliers", outliers["outlier_count"]),
        ("Outlier Percentage (%)", outliers["outlier_percentage"]),
        ("Hypothesis Tests",
         summary["hypothesis_test_count"]),
        ("Statistically Significant Tests",
         summary["significant_hypothesis_tests"]),
        ("Correlation Pairs", summary["correlation_pairs"]),
        ("", ""),
        ("KEY INTERPRETATION", ""),
        (
            "Delivery and Satisfaction",
            "Statistically significant relationship detected",
        ),
        (
            "Customer Segment Profit",
            "No significant mean difference detected",
        ),
        (
            "Regional Returns",
            "No significant association detected",
        ),
        (
            "Discount and Profit",
            "Statistically significant mean difference detected",
        ),
    ]

    for row in content:
        ws.append(row)

    for row_number in [2, 12, 21]:
        for cell in ws[row_number]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                "solid",
                fgColor="4472C4",
            )

    for row_number in range(3, ws.max_row + 1):
        ws.cell(row=row_number, column=1).font = Font(
            bold=True,
            color="17365D",
        )

    for row_number in range(6, 10):
        ws.cell(row=row_number, column=2).number_format = "$#,##0.00"

    for row_number in [13, 14]:
        ws.cell(row=row_number, column=2).number_format = "$#,##0.00"

    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 65
    ws.freeze_panes = "A3"
    ws.sheet_view.showGridLines = False


def create_visualizations_sheet(wb):
    ws = wb.create_sheet("Visualizations")

    style_title(ws, "DAY 16 — BUSINESS VISUALIZATIONS", 12)

    chart_files = [
        "monthly_revenue_profit_trend.png",
        "average_profit_by_segment.png",
        "delivery_vs_satisfaction.png",
        "correlation_heatmap.png",
        "profit_distribution_outliers.png",
        "return_rate_by_region.png",
    ]

    positions = [
        "A3",
        "G3",
        "A25",
        "G25",
        "A47",
        "G47",
    ]

    for filename, position in zip(chart_files, positions):
        image_path = CHART_DIR / filename

        if image_path.exists():
            image = ExcelImage(str(image_path))
            image.width = 480
            image.height = 280
            ws.add_image(image, position)

    ws.sheet_view.showGridLines = False


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary = load_summary()

    wb = Workbook()
    default_sheet = wb.active
    wb.remove(default_sheet)

    create_executive_summary(wb, summary)
    create_kpi_sheet(wb, summary)

    for sheet_name, csv_file in list(SHEETS.items())[2:]:
        title = sheet_name.upper().replace("_", " ")
        add_dataframe_sheet(
            wb,
            sheet_name,
            csv_file,
            f"DAY 16 — {title}",
        )

    create_visualizations_sheet(wb)

    wb.save(OUTPUT_FILE)

    print("=" * 60)
    print("DAY 16 — EXCEL REPORT GENERATION")
    print("=" * 60)
    print(f"Workbook: {OUTPUT_FILE}")
    print(f"Worksheets: {len(wb.sheetnames)}")

    for sheet_name in wb.sheetnames:
        print(f"Created sheet: {sheet_name}")

    print("\nExcel report generated successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()
