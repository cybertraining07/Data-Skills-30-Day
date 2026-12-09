
"""Automated tests for Day 17 Predictive Analytics."""

from pathlib import Path
import json

import joblib
import pandas as pd
from openpyxl import load_workbook


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"


def test_dataset_has_expected_shape():
    df = pd.read_csv(DATA_DIR / "retail_business_data.csv")
    assert df.shape == (5000, 17)


def test_dataset_has_no_missing_values():
    df = pd.read_csv(DATA_DIR / "retail_business_data.csv")
    assert df.isnull().sum().sum() == 0


def test_dataset_has_unique_order_ids():
    df = pd.read_csv(DATA_DIR / "retail_business_data.csv")
    assert df["order_id"].is_unique


def test_profit_is_numeric():
    df = pd.read_csv(DATA_DIR / "retail_business_data.csv")
    assert pd.api.types.is_numeric_dtype(df["profit"])


def test_model_comparison_contains_four_models():
    df = pd.read_csv(OUTPUT_DIR / "model_comparison.csv")

    assert len(df) == 4
    assert {"MAE", "RMSE", "R2"}.issubset(df.columns)


def test_model_metrics_are_finite():
    df = pd.read_csv(OUTPUT_DIR / "model_comparison.csv")

    metrics = df[["MAE", "RMSE", "R2"]]

    assert metrics.notna().all().all()
    assert metrics.map(lambda value: abs(value) != float("inf")).all().all()


def test_predictions_contain_1000_rows():
    df = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")
    assert len(df) == 1000


def test_predictions_have_actual_and_predicted_values():
    df = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")
    columns = {str(col).lower() for col in df.columns}

    actual_names = {
        "actual_profit", "actual", "y_true", "actual_value"
    }

    predicted_names = {
        "predicted_profit", "predicted", "y_pred", "predicted_value"
    }

    assert columns.intersection(actual_names)
    assert columns.intersection(predicted_names)


def test_predictions_are_numeric_and_not_missing():
    df = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")

    actual_col = next(
        col for col in df.columns
        if str(col).lower() in {
            "actual_profit", "actual", "y_true", "actual_value"
        }
    )

    predicted_col = next(
        col for col in df.columns
        if str(col).lower() in {
            "predicted_profit", "predicted", "y_pred", "predicted_value"
        }
    )

    assert pd.api.types.is_numeric_dtype(df[actual_col])
    assert pd.api.types.is_numeric_dtype(df[predicted_col])

    assert df[[actual_col, predicted_col]].notna().all().all()


def test_feature_importance_has_11_features():
    df = pd.read_csv(OUTPUT_DIR / "feature_importance.csv")

    assert len(df) == 11
    assert {"Feature", "Importance"}.issubset(df.columns)


def test_feature_importance_values_are_valid():
    """Permutation importance can legitimately contain negative values."""
    df = pd.read_csv(OUTPUT_DIR / "feature_importance.csv")

    importance = df["Importance"]

    assert importance.notna().all()
    assert importance.map(
        lambda value: abs(value) != float("inf")
    ).all()

    # At least one feature should have a positive importance score.
    assert (importance > 0).any()


def test_trained_model_exists_and_loads():
    model_path = OUTPUT_DIR / "best_profit_prediction_model.joblib"

    assert model_path.exists()

    model = joblib.load(model_path)

    assert model is not None


def test_model_summary_is_valid_json():
    summary_path = OUTPUT_DIR / "model_summary.json"

    with open(summary_path, "r", encoding="utf-8") as file:
        summary = json.load(file)

    assert isinstance(summary, dict)


def test_all_five_visualizations_exist():
    expected_charts = [
        "model_error_comparison.png",
        "model_r2_comparison.png",
        "actual_vs_predicted_profit.png",
        "prediction_residual_distribution.png",
        "top_feature_importance.png",
    ]

    for filename in expected_charts:
        path = CHART_DIR / filename

        assert path.exists()
        assert path.stat().st_size > 0


def test_excel_report_has_six_worksheets():
    report_path = OUTPUT_DIR / "Day17_Predictive_Analytics_Report.xlsx"

    workbook = load_workbook(report_path, read_only=True)

    expected_sheets = {
        "Executive Summary",
        "Model Comparison",
        "Feature Importance",
        "Test Predictions",
        "Prediction Error Analysis",
        "Visualizations",
    }

    assert set(workbook.sheetnames) == expected_sheets

    workbook.close()


def test_prediction_errors_are_calculable():
    df = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")

    actual_col = next(
        col for col in df.columns
        if str(col).lower() in {
            "actual_profit", "actual", "y_true", "actual_value"
        }
    )

    predicted_col = next(
        col for col in df.columns
        if str(col).lower() in {
            "predicted_profit", "predicted", "y_pred", "predicted_value"
        }
    )

    residuals = df[actual_col] - df[predicted_col]

    assert residuals.notna().all()
    assert len(residuals) == 1000
