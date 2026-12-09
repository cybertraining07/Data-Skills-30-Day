
"""DAY 19 — EXCEL MODEL OPTIMIZATION REPORT"""

from pathlib import Path
import json

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as XLImage

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

REPORT_FILE = OUTPUT_DIR / "Day19_Model_Optimization_Report.xlsx"


def load_results():
    baseline = pd.read_csv(
        OUTPUT_DIR / "baseline_model_comparison.csv"
    )

    optimized = pd.read_csv(
        OUTPUT_DIR / "hyperparameter_tuning_results.csv"
    )

    comparison = pd.read_csv(
        OUTPUT_DIR / "all_model_comparison.csv"
    )

    with open(
        OUTPUT_DIR / "hyperparameter_summary.json",
        encoding="utf-8",
    ) as file:
        summary = json.load(file)

    return baseline, optimized, comparison, summary


def create_report():
    baseline, optimized, comparison, summary = load_results()

    with pd.ExcelWriter(REPORT_FILE, engine="openpyxl") as writer:

        executive = pd.DataFrame([
            ["Project", "Day19 — Model Optimization"],
            ["Objective", "Predict net revenue"],
            ["Dataset records", summary["dataset_rows"]],
            ["Training records", summary["training_rows"]],
            ["Testing records", summary["testing_rows"]],
            ["Cross-validation folds", summary["cross_validation_folds"]],
            ["Best optimized model", summary["best_optimized_model"]],
            ["Random Forest search", "RandomizedSearchCV"],
            ["Extra Trees search", "GridSearchCV"],
        ], columns=["Metric", "Value"])

        executive.to_excel(
            writer,
            sheet_name="Executive Summary",
            index=False,
        )

        baseline.to_excel(
            writer,
            sheet_name="Baseline Models",
            index=False,
        )

        optimized.to_excel(
            writer,
            sheet_name="Optimized Models",
            index=False,
        )

        comparison.to_excel(
            writer,
            sheet_name="All Model Comparison",
            index=False,
        )

        rf_parameters = pd.DataFrame(
            list(summary["random_forest_search"]["best_parameters"].items()),
            columns=["Parameter", "Best Value"],
        )

        rf_parameters.to_excel(
            writer,
            sheet_name="Random Forest Parameters",
            index=False,
        )

        et_parameters = pd.DataFrame(
            list(summary["extra_trees_search"]["best_parameters"].items()),
            columns=["Parameter", "Best Value"],
        )

        et_parameters.to_excel(
            writer,
            sheet_name="Extra Trees Parameters",
            index=False,
        )

        methodology = pd.DataFrame([
            ["Prediction target", "net_revenue"],
            ["Train/test split", "80% training / 20% testing"],
            ["Random state", 42],
            ["Cross-validation", "3-fold during hyperparameter tuning"],
            ["Random Forest optimization", "RandomizedSearchCV, 12 candidates"],
            ["Extra Trees optimization", "GridSearchCV, 8 candidates"],
            ["Evaluation metrics", "RMSE, MAE, R²"],
            ["Preprocessing", "Median imputation, scaling, one-hot encoding"],
            ["Leakage prevention", "Excluded revenue outcomes and post-transaction fields"],
            ["Important limitation", "Random split evaluation; not a time-based forecast"],
        ], columns=["Method", "Description"])

        methodology.to_excel(
            writer,
            sheet_name="Methodology",
            index=False,
        )

    workbook = load_workbook(REPORT_FILE)

    # Apply consistent formatting.
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for cell in worksheet[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF",
            )
            cell.fill = header_fill
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
            )

        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            column_letter = get_column_letter(
                column_cells[0].column
            )

            worksheet.column_dimensions[column_letter].width = min(
                max(max_length + 3, 14),
                55,
            )

    # Add charts to a dedicated sheet.
    chart_sheet = workbook.create_sheet("Visualizations")

    chart_sheet["A1"] = "DAY 19 — MODEL OPTIMIZATION CHARTS"
    chart_sheet["A1"].font = Font(
        bold=True,
        size=16,
        color="1F4E78",
    )

    chart_files = [
        "model_rmse_comparison.png",
        "model_mae_comparison.png",
        "model_r2_comparison.png",
        "random_forest_optimization_comparison.png",
    ]

    positions = ["A3", "J3", "A25", "J25"]

    for filename, position in zip(chart_files, positions):
        image_path = CHART_DIR / filename

        if image_path.exists():
            image = XLImage(str(image_path))
            image.width = 620
            image.height = 340
            chart_sheet.add_image(image, position)

    workbook.save(REPORT_FILE)

    print("=" * 60)
    print("DAY 19 — EXCEL REPORT")
    print("=" * 60)
    print("Workbook:", REPORT_FILE)
    print("Worksheets:", len(workbook.sheetnames))

    for sheet in workbook.sheetnames:
        print("Created sheet:", sheet)

    print("Excel report size:", REPORT_FILE.stat().st_size, "bytes")
    print("\nEXCEL REPORT GENERATION COMPLETED")


if __name__ == "__main__":
    create_report()
