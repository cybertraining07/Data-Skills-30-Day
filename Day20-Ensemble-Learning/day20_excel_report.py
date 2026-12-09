
"""
DAY 20 — ENSEMBLE LEARNING EXCEL REPORT
"""

from pathlib import Path
import json

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image as ExcelImage
from openpyxl.utils import get_column_letter


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

REPORT_FILE = OUTPUT_DIR / "Day20_Ensemble_Learning_Report.xlsx"


def style_worksheet(ws):
    """Apply consistent formatting to worksheet headers."""

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )
        cell.alignment = Alignment(horizontal="center")

    for column_cells in ws.columns:
        max_length = max(
            len(str(cell.value)) if cell.value is not None else 0
            for cell in column_cells
        )

        column_letter = get_column_letter(
            column_cells[0].column
        )

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 3, 14),
            42,
        )


def add_dataframe_sheet(workbook, sheet_name, dataframe):
    """Write a DataFrame into a worksheet."""

    ws = workbook.create_sheet(sheet_name)

    ws.append(list(dataframe.columns))

    for row in dataframe.itertuples(index=False, name=None):
        ws.append(list(row))

    style_worksheet(ws)

    return ws


def add_summary_sheet(workbook, summary):
    ws = workbook.active
    ws.title = "Executive Summary"

    ws.append(["DAY 20 — ENSEMBLE LEARNING"])
    ws.append(["Metric", "Value"])

    summary_rows = [
        ("Project", summary["project"]),
        ("Prediction Target", summary["target"]),
        ("Dataset Records", summary["dataset_rows"]),
        ("Feature Count", summary["feature_count"]),
        ("Training Records", summary["training_records"]),
        ("Testing Records", summary["testing_records"]),
        ("Cross-validation Folds", summary["cross_validation_folds"]),
        ("Models Evaluated", summary["models_evaluated"]),
        ("Best Model", summary["best_model"]),
        ("Best Test RMSE", summary["best_test_rmse"]),
        ("Best Test MAE", summary["best_test_mae"]),
        ("Best Test R²", summary["best_test_r2"]),
    ]

    for row in summary_rows:
        ws.append(list(row))

    ws["A1"].font = Font(
        bold=True,
        size=16,
        color="FFFFFF",
    )
    ws["A1"].fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    ws.merge_cells("A1:B1")

    for cell in ws[2]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="4472C4",
        )

    ws.column_dimensions["A"].width = 32
    ws.column_dimensions["B"].width = 35

    return ws


def add_methodology_sheet(workbook):
    ws = workbook.create_sheet("Methodology")

    rows = [
        ["Methodology", "Description"],
        ["Dataset", "5,000 retail transactions"],
        ["Target", "net_revenue"],
        ["Train-test split", "80% training / 20% testing"],
        ["Random state", "42"],
        ["Cross-validation", "5-fold KFold on training data"],
        ["Numerical preprocessing", "Median imputation and StandardScaler"],
        ["Categorical preprocessing", "Most-frequent imputation and OneHotEncoder"],
        ["Evaluation metrics", "RMSE, MAE, R²"],
        ["Models", "Ridge, Random Forest, Extra Trees, Voting, Bagging, AdaBoost, Gradient Boosting, HistGradientBoosting"],
        ["Leakage prevention", "Excluded identifiers and post-transaction outcome fields"],
        ["Best model", "Gradient Boosting"],
        ["Important limitation", "Feature importance is not causal evidence"],
        ["Prediction scope", "Transaction-level net revenue, not future time-series forecasting"],
    ]

    for row in rows:
        ws.append(row)

    style_worksheet(ws)

    return ws


def add_visualizations_sheet(workbook):
    ws = workbook.create_sheet("Visualizations")

    ws["A1"] = "DAY 20 — ENSEMBLE LEARNING VISUALIZATIONS"
    ws["A1"].font = Font(bold=True, size=16)

    chart_files = [
        "ensemble_rmse_comparison.png",
        "ensemble_mae_comparison.png",
        "ensemble_r2_comparison.png",
        "gradient_boosting_feature_importance.png",
    ]

    positions = ["A3", "A32", "A61", "A90"]

    for filename, position in zip(chart_files, positions):
        image_path = CHART_DIR / filename

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        image = ExcelImage(str(image_path))
        image.width = 720
        image.height = 420

        ws.add_image(image, position)

    ws.column_dimensions["A"].width = 24

    return ws


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("DAY 20 — EXCEL REPORT GENERATION")
    print("=" * 60)

    results_file = OUTPUT_DIR / "ensemble_model_comparison.csv"
    summary_file = OUTPUT_DIR / "ensemble_summary.json"
    importance_file = (
        OUTPUT_DIR / "gradient_boosting_feature_importance.csv"
    )

    results = pd.read_csv(results_file)
    importance = pd.read_csv(importance_file)

    with open(summary_file, encoding="utf-8") as file:
        summary = json.load(file)

    workbook = Workbook()

    add_summary_sheet(workbook, summary)

    add_dataframe_sheet(
        workbook,
        "Model Comparison",
        results,
    )

    add_dataframe_sheet(
        workbook,
        "Feature Importance",
        importance,
    )

    add_methodology_sheet(workbook)
    add_visualizations_sheet(workbook)

    workbook.save(REPORT_FILE)

    check = pd.ExcelFile(REPORT_FILE)

    print(f"\nWorkbook: {REPORT_FILE}")
    print(f"Worksheets: {len(check.sheet_names)}")

    for sheet in check.sheet_names:
        print(f"Created sheet: {sheet}")

    print(f"Report size: {REPORT_FILE.stat().st_size:,} bytes")
    print("\nEXCEL REPORT GENERATION COMPLETED")


if __name__ == "__main__":
    main()
