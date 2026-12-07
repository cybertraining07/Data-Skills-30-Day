
from pathlib import Path

import pandas as pd

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import (
    Font,
    PatternFill,
    Border,
    Side,
    Alignment,
)
from openpyxl.utils import get_column_letter

from day12_analysis import (
    load_experiment_data,
    calculate_conversion_metrics,
    perform_ab_test,
    calculate_confidence_interval,
    calculate_business_impact,
)


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

REPORT_FILE = OUTPUT_DIR / "Day12_AB_Testing_Report.xlsx"


# --------------------------------------------------
# EXCEL FORMATTING
# --------------------------------------------------

def format_worksheet(ws):
    """Apply consistent professional formatting."""

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11,
    )

    thin_border = Border(
        bottom=Side(
            style="thin",
            color="D9E2F3",
        )
    )

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.border = thin_border
            cell.alignment = Alignment(
                vertical="center",
            )

    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = False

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
            max(max_length + 4, 14),
            40,
        )

    ws.row_dimensions[1].height = 25


def write_table(ws, headers, rows):
    """Write a header and data rows into a worksheet."""

    ws.append(headers)

    for row in rows:
        ws.append(row)

    format_worksheet(ws)


# --------------------------------------------------
# CREATE EXCEL REPORT
# --------------------------------------------------

def create_excel_report():
    """Generate the complete five-sheet A/B testing report."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("\nCreating Day 12 Excel report...")

    # Load data and calculate all metrics.
    df = load_experiment_data()

    summary = calculate_conversion_metrics(df)

    test_results = perform_ab_test(summary)

    confidence = calculate_confidence_interval(summary)

    impact = calculate_business_impact(summary)

    control = summary.loc["A"]
    treatment = summary.loc["B"]

    # Create workbook.
    wb = Workbook()

    # --------------------------------------------------
    # SHEET 1: EXECUTIVE SUMMARY
    # --------------------------------------------------

    ws = wb.active
    ws.title = "Executive Summary"

    executive_rows = [
        ["Experiment", "Website Conversion A/B Test"],
        ["Control Group", "A"],
        ["Treatment Group", "B"],
        ["Control Visitors", int(control["visitors"])],
        ["Treatment Visitors", int(treatment["visitors"])],
        ["Control Purchases", int(control["purchases"])],
        ["Treatment Purchases", int(treatment["purchases"])],
        ["Control Conversion Rate", float(control["conversion_rate"])],
        ["Treatment Conversion Rate", float(treatment["conversion_rate"])],
        ["Absolute Lift", impact["absolute_lift"]],
        ["Relative Lift (%)", impact["relative_lift"]],
        ["P-value", test_results["p_value"]],
        ["Statistically Significant", test_results["significant"]],
        ["Additional Purchases", impact["additional_purchases"]],
        ["Conclusion", (
            "Treatment performed significantly better"
            if test_results["significant"]
            else "No statistically significant improvement detected"
        )],
    ]

    write_table(
        ws,
        ["Metric", "Result"],
        executive_rows,
    )

    for row in range(2, ws.max_row + 1):
        metric = ws.cell(row, 1).value

        if metric in [
            "Control Conversion Rate",
            "Treatment Conversion Rate",
            "Absolute Lift",
        ]:
            ws.cell(row, 2).number_format = "0.00%"

        elif metric == "Relative Lift (%)":
            ws.cell(row, 2).number_format = '0.00"%"'

        elif metric == "P-value":
            ws.cell(row, 2).number_format = "0.000000"

    # --------------------------------------------------
    # SHEET 2: CONVERSION ANALYSIS
    # --------------------------------------------------

    ws = wb.create_sheet("Conversion Analysis")

    conversion_rows = []

    for group in ["A", "B"]:
        row = summary.loc[group]

        conversion_rows.append([
            group,
            int(row["visitors"]),
            int(row["purchases"]),
            float(row["conversion_rate"]),
            int(row["visitors"] - row["purchases"]),
        ])

    write_table(
        ws,
        [
            "Group",
            "Visitors",
            "Purchases",
            "Conversion Rate",
            "Non-Purchases",
        ],
        conversion_rows,
    )

    for row in range(2, ws.max_row + 1):
        ws.cell(row, 4).number_format = "0.00%"

    # Add conversion rate chart.
    chart = BarChart()

    chart.title = "Conversion Rate by Experiment Group"
    chart.y_axis.title = "Conversion Rate"
    chart.x_axis.title = "Experiment Group"

    chart.style = 10
    chart.height = 8
    chart.width = 15

    data = Reference(
        ws,
        min_col=4,
        min_row=1,
        max_row=3,
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=3,
    )

    chart.add_data(
        data,
        titles_from_data=True,
    )

    chart.set_categories(categories)

    ws.add_chart(chart, "G2")

    # --------------------------------------------------
    # SHEET 3: STATISTICAL RESULTS
    # --------------------------------------------------

    ws = wb.create_sheet("Statistical Results")

    statistical_rows = [
        ["Statistical Test", "Two-Proportion Z-Test"],
        ["Test Direction", "Two-Sided"],
        ["Significance Level", 0.05],
        ["Z-Score", test_results["z_score"]],
        ["P-Value", test_results["p_value"]],
        ["Statistically Significant", test_results["significant"]],
        ["Confidence Level", 0.95],
        ["Confidence Interval Lower Bound", confidence["ci_lower"]],
        ["Confidence Interval Upper Bound", confidence["ci_upper"]],
        ["Confidence Interval Includes Zero", (
            confidence["ci_lower"] <= 0 <= confidence["ci_upper"]
        )],
    ]

    write_table(
        ws,
        ["Statistical Metric", "Result"],
        statistical_rows,
    )

    for row in range(2, ws.max_row + 1):
        metric = ws.cell(row, 1).value

        if metric in [
            "Significance Level",
            "Confidence Level",
            "Confidence Interval Lower Bound",
            "Confidence Interval Upper Bound",
        ]:
            ws.cell(row, 2).number_format = "0.00%"

        elif metric == "P-Value":
            ws.cell(row, 2).number_format = "0.000000"

    # --------------------------------------------------
    # SHEET 4: BUSINESS IMPACT
    # --------------------------------------------------

    ws = wb.create_sheet("Business Impact")

    business_rows = [
        ["Absolute Lift", impact["absolute_lift"]],
        ["Absolute Lift (Percentage Points)",
         impact["absolute_lift_percentage_points"]],
        ["Relative Lift (%)", impact["relative_lift"]],
        ["Additional Purchases", impact["additional_purchases"]],
        ["Control Purchases", impact["control_purchases"]],
        ["Treatment Purchases", impact["treatment_purchases"]],
        ["Interpretation",
         "Treatment group had a higher observed conversion rate."],
        ["Data Limitation",
         "This experiment uses simulated data."],
    ]

    write_table(
        ws,
        ["Business Metric", "Result"],
        business_rows,
    )

    for row in range(2, ws.max_row + 1):
        metric = ws.cell(row, 1).value

        if metric == "Absolute Lift":
            ws.cell(row, 2).number_format = "0.00%"

        elif metric == "Absolute Lift (Percentage Points)":
            ws.cell(row, 2).number_format = '0.00" pp"'

        elif metric == "Relative Lift (%)":
            ws.cell(row, 2).number_format = '0.00"%"'

    # --------------------------------------------------
    # SHEET 5: EXPERIMENT DATA
    # --------------------------------------------------

    ws = wb.create_sheet("Experiment Data")

    export_df = df.copy()

    export_df["experiment_date"] = pd.to_datetime(
        export_df["experiment_date"]
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    ws.append(list(export_df.columns))

    for record in export_df.itertuples(
        index=False,
        name=None,
    ):
        ws.append(list(record))

    format_worksheet(ws)

    ws.auto_filter.ref = ws.dimensions

    # --------------------------------------------------
    # FINAL WORKBOOK SETTINGS
    # --------------------------------------------------

    for worksheet in wb.worksheets:
        worksheet.sheet_properties.pageSetUpPr.fitToPage = True
        worksheet.page_setup.fitToWidth = 1
        worksheet.page_setup.fitToHeight = 0

    wb.save(REPORT_FILE)

    # Verify workbook.
    check_wb = Workbook()
    check_wb = __import__("openpyxl").load_workbook(
        REPORT_FILE,
        read_only=False,
    )

    print("\nExcel report created successfully.")
    print(f"File: {REPORT_FILE}")
    print(f"Worksheets: {check_wb.sheetnames}")

    chart_count = sum(
        len(sheet._charts)
        for sheet in check_wb.worksheets
    )

    print(f"Charts: {chart_count}")
    print(f"Experiment records: {len(df)}")

    check_wb.close()

    return REPORT_FILE


# --------------------------------------------------
# SCRIPT ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    create_excel_report()
