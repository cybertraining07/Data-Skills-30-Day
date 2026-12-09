
"""
Day 17 - Predictive Analytics Excel Report
Creates a multi-sheet business report with model results,
test predictions, feature importance, and embedded charts.
"""

from pathlib import Path
import json

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.drawing.image import Image as XLImage
from openpyxl.utils import get_column_letter


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

REPORT_PATH = OUTPUT_DIR / "Day17_Predictive_Analytics_Report.xlsx"


def load_data():
    comparison = pd.read_csv(OUTPUT_DIR / "model_comparison.csv")
    importance = pd.read_csv(OUTPUT_DIR / "feature_importance.csv")
    predictions = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")

    with open(OUTPUT_DIR / "model_summary.json", "r", encoding="utf-8") as file:
        summary = json.load(file)

    return comparison, importance, predictions, summary


def write_dataframe(ws, df):
    """Write a DataFrame to a worksheet."""
    ws.append([str(column) for column in df.columns])

    for row in df.itertuples(index=False, name=None):
        ws.append([
            value.item() if hasattr(value, "item") else value
            for value in row
        ])


def style_worksheet(ws):
    """Apply consistent professional formatting."""
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(horizontal="center")

    for column_cells in ws.columns:
        column_letter = get_column_letter(column_cells[0].column)
        max_length = max(
            (len(str(cell.value)) if cell.value is not None else 0)
            for cell in column_cells
        )
        ws.column_dimensions[column_letter].width = min(max(max_length + 3, 12), 35)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    comparison, importance, predictions, summary = load_data()

    workbook = Workbook()

    # -----------------------------------------------------
    # 1. Executive Summary
    # -----------------------------------------------------
    ws = workbook.active
    ws.title = "Executive Summary"

    ws.append(["DAY 17 - PREDICTIVE ANALYTICS"])
    ws.append(["Business Objective", "Predict retail order profit using machine learning"])
    ws.append(["Prediction Target", "profit"])
    ws.append(["Dataset Records", 5000])
    ws.append(["Training Records", 4000])
    ws.append(["Test Records", len(predictions)])
    ws.append(["Models Evaluated", len(comparison)])

    best_row = comparison.sort_values("RMSE").iloc[0]

    ws.append(["Best Model by RMSE", str(best_row.iloc[0])])
    ws.append(["Best Model RMSE", float(best_row["RMSE"])])
    ws.append(["Best Model MAE", float(best_row["MAE"])])
    ws.append(["Best Model R²", float(best_row["R2"])])
    ws.append([])
    ws.append(["Methodology"])
    ws.append(["80/20 train-test split"])
    ws.append(["Preprocessing and feature engineering"])
    ws.append(["Dummy, Linear Regression, Random Forest, Gradient Boosting"])
    ws.append(["Evaluation using MAE, RMSE, and R²"])
    ws.append([])
    ws.append(["Important Limitation"])
    ws.append([
        "This project uses simulated retail data. "
        "Results are experimental and are not evidence of production performance."
    ])

    ws["A1"].font = Font(size=16, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor="1F4E78")
    ws.merge_cells("A1:B1")
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 95
    ws.freeze_panes = "A2"

    # -----------------------------------------------------
    # 2. Model Comparison
    # -----------------------------------------------------
    ws = workbook.create_sheet("Model Comparison")
    write_dataframe(ws, comparison)
    style_worksheet(ws)

    # Add a native Excel bar chart for MAE and RMSE.
    metric_columns = {
        str(column).strip().upper(): index + 1
        for index, column in enumerate(comparison.columns)
    }

    if "MAE" in metric_columns and "RMSE" in metric_columns:
        chart = BarChart()
        chart.type = "col"
        chart.style = 10
        chart.title = "Model Error Comparison"
        chart.y_axis.title = "Error ($)"
        chart.x_axis.title = "Model"

        data = Reference(
            ws,
            min_col=metric_columns["MAE"],
            max_col=metric_columns["RMSE"],
            min_row=1,
            max_row=len(comparison) + 1,
        )
        categories = Reference(ws, min_col=1, min_row=2, max_row=len(comparison) + 1)

        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)
        chart.height = 8
        chart.width = 16
        ws.add_chart(chart, "G2")

    # -----------------------------------------------------
    # 3. Feature Importance
    # -----------------------------------------------------
    ws = workbook.create_sheet("Feature Importance")
    write_dataframe(ws, importance.sort_values(
        "Importance", ascending=False
    ))
    style_worksheet(ws)

    # -----------------------------------------------------
    # 4. Test Predictions
    # -----------------------------------------------------
    ws = workbook.create_sheet("Test Predictions")
    write_dataframe(ws, predictions)
    style_worksheet(ws)

    # -----------------------------------------------------
    # 5. Prediction Error Analysis
    # -----------------------------------------------------
    ws = workbook.create_sheet("Prediction Error Analysis")

    actual_col = next(
        col for col in predictions.columns
        if str(col).lower() in {
            "actual_profit", "actual", "y_true", "actual_value"
        }
    )
    predicted_col = next(
        col for col in predictions.columns
        if str(col).lower() in {
            "predicted_profit", "predicted", "y_pred", "predicted_value"
        }
    )

    error_df = pd.DataFrame({
        "Actual Profit": predictions[actual_col],
        "Predicted Profit": predictions[predicted_col],
    })
    error_df["Residual"] = (
        error_df["Actual Profit"] - error_df["Predicted Profit"]
    )
    error_df["Absolute Error"] = error_df["Residual"].abs()

    write_dataframe(ws, error_df)
    style_worksheet(ws)

    # -----------------------------------------------------
    # 6. Visualizations
    # -----------------------------------------------------
    ws = workbook.create_sheet("Visualizations")
    ws["A1"] = "DAY 17 - MODEL VISUALIZATIONS"
    ws["A1"].font = Font(size=16, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor="1F4E78")
    ws.merge_cells("A1:J1")

    chart_files = [
        "model_error_comparison.png",
        "model_r2_comparison.png",
        "actual_vs_predicted_profit.png",
        "prediction_residual_distribution.png",
        "top_feature_importance.png",
    ]

    positions = ["A3", "J3", "A25", "J25", "A47"]

    for filename, position in zip(chart_files, positions):
        image_path = CHART_DIR / filename

        if image_path.exists():
            image = XLImage(str(image_path))
            image.width = 620
            image.height = 370
            ws.add_image(image, position)

    # -----------------------------------------------------
    # Save workbook
    # -----------------------------------------------------
    workbook.save(REPORT_PATH)

    print("=" * 60)
    print("DAY 17 EXCEL REPORT CREATED")
    print("=" * 60)
    print(f"Workbook: {REPORT_PATH}")
    print(f"Worksheets: {len(workbook.sheetnames)}")

    for sheet in workbook.sheetnames:
        print(f"- {sheet}")

    print(f"\nFile size: {REPORT_PATH.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
