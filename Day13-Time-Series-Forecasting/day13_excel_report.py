
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_FILE = OUTPUT_DIR / "Day13_Sales_Forecasting_Report.xlsx"


def build_report():
    daily = pd.read_csv(DATA_DIR / "daily_sales.csv")
    analysis = pd.read_csv(OUTPUT_DIR / "time_series_analysis.csv")
    summary = pd.read_csv(OUTPUT_DIR / "sales_summary.csv")
    weekday = pd.read_csv(OUTPUT_DIR / "weekday_analysis.csv")
    monthly = pd.read_csv(OUTPUT_DIR / "monthly_analysis.csv")
    models = pd.read_csv(OUTPUT_DIR / "forecast_model_comparison.csv")
    forecasts = pd.read_csv(OUTPUT_DIR / "sales_forecasts.csv")

    # Executive summary
    summary["value"] = pd.to_numeric(summary["value"])
    summary_table = summary.copy()
    summary_table["metric"] = summary_table["Unnamed: 0"]
    summary_table = summary_table[["metric", "value"]]

    best_rmse = models.loc[models["RMSE"].idxmin()]
    best_mae = models.loc[models["MAE"].idxmin()]
    best_mape = models.loc[models["MAPE"].idxmin()]

    executive = pd.DataFrame({
        "Metric": [
            "Total Revenue",
            "Average Daily Revenue",
            "Total Orders",
            "Total Units Sold",
            "Best Model by RMSE",
            "Lowest MAE Model",
            "Lowest MAPE Model",
            "Best RMSE",
            "Lowest MAE",
            "Lowest MAPE",
        ],
        "Result": [
            daily["revenue"].sum(),
            daily["revenue"].mean(),
            daily["orders"].sum(),
            daily["units_sold"].sum(),
            best_rmse["Model"],
            best_mae["Model"],
            best_mape["Model"],
            best_rmse["RMSE"],
            best_mae["MAE"],
            best_mape["MAPE"],
        ],
    })

    # Create workbook
    with pd.ExcelWriter(REPORT_FILE, engine="openpyxl") as writer:
        executive.to_excel(
            writer, sheet_name="Executive Summary", index=False
        )
        daily.to_excel(
            writer, sheet_name="Daily Sales", index=False
        )
        analysis.to_excel(
            writer, sheet_name="Time Series Analysis", index=False
        )
        summary_table.to_excel(
            writer, sheet_name="Sales Summary", index=False
        )
        weekday.to_excel(
            writer, sheet_name="Weekday Analysis", index=False
        )
        monthly.to_excel(
            writer, sheet_name="Monthly Analysis", index=False
        )
        models.to_excel(
            writer, sheet_name="Model Comparison", index=False
        )
        forecasts.to_excel(
            writer, sheet_name="Forecast Results", index=False
        )

    # Format workbook
    workbook = load_workbook(REPORT_FILE)

    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for cell in worksheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="1F4E78",
                end_color="1F4E78",
                fill_type="solid",
            )
            cell.alignment = Alignment(horizontal="center")

        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )
            column_letter = get_column_letter(
                column_cells[0].column
            )
            worksheet.column_dimensions[column_letter].width = min(
                max_length + 3, 28
            )

    # Add a model comparison chart
    worksheet = workbook["Model Comparison"]

    chart = BarChart()
    chart.type = "bar"
    chart.style = 10
    chart.title = "Forecast Model Performance"
    chart.y_axis.title = "Model"
    chart.x_axis.title = "Error"
    chart.height = 8
    chart.width = 16

    data = Reference(
        worksheet,
        min_col=2,
        max_col=4,
        min_row=1,
        max_row=4,
    )
    categories = Reference(
        worksheet,
        min_col=1,
        min_row=2,
        max_row=4,
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    worksheet.add_chart(chart, "F2")

    workbook.save(REPORT_FILE)

    print("=" * 65)
    print("DAY 13: EXCEL BUSINESS REPORT")
    print("=" * 65)
    print("\nWorkbook created successfully.")
    print("File:", REPORT_FILE)
    print("\nWorksheets:")
    for sheet in workbook.sheetnames:
        print("-", sheet)

    print("\nForecasting highlights:")
    print("Best RMSE model:", best_rmse["Model"])
    print("Best MAE model:", best_mae["Model"])
    print("Best MAPE model:", best_mape["Model"])
    print("=" * 65)


if __name__ == "__main__":
    build_report()
