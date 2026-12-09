
"""
DAY 20 — ENSEMBLE LEARNING TEST SUITE
"""

from pathlib import Path
import sys
import json

import joblib
import numpy as np
import pandas as pd
import pytest
from openpyxl import load_workbook

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

from day20_ensemble_learning import (
    load_data,
    prepare_features,
    build_preprocessor,
    build_models,
    TARGET,
    RANDOM_STATE,
)


# ---------------------------------------------------------
# FIXTURES
# ---------------------------------------------------------

@pytest.fixture(scope="module")
def dataset():
    return load_data()


@pytest.fixture(scope="module")
def prepared_data(dataset):
    return prepare_features(dataset)


# ---------------------------------------------------------
# DATASET TESTS
# ---------------------------------------------------------

def test_dataset_shape(dataset):
    assert dataset.shape == (5000, 21)


def test_dataset_has_no_missing_values(dataset):
    assert dataset.isnull().sum().sum() == 0


def test_dataset_has_no_duplicates(dataset):
    assert dataset.duplicated().sum() == 0


def test_target_exists(dataset):
    assert TARGET in dataset.columns


def test_target_is_nonnegative(dataset):
    assert (dataset[TARGET] >= 0).all()


# ---------------------------------------------------------
# FEATURE ENGINEERING TESTS
# ---------------------------------------------------------

def test_feature_target_shapes(prepared_data):
    X, y, _, _ = prepared_data

    assert X.shape == (5000, 12)
    assert len(y) == 5000


def test_target_excluded_from_features(prepared_data):
    X, _, _, _ = prepared_data

    assert TARGET not in X.columns


def test_leakage_columns_excluded(prepared_data):
    X, _, _, _ = prepared_data

    excluded = {
        "order_id",
        "order_date",
        "gross_revenue",
        "cost",
        "profit",
        "delivery_days",
        "satisfaction_score",
        "is_returned",
    }

    assert excluded.isdisjoint(X.columns)


def test_feature_groups(prepared_data):
    _, _, numeric, categorical = prepared_data

    assert len(numeric) == 8
    assert len(categorical) == 4


def test_date_features_created(dataset):
    expected = {
        "order_month",
        "order_quarter",
        "order_weekday",
        "order_year",
    }

    assert expected.issubset(dataset.columns)


def test_preprocessor_creation(prepared_data):
    _, _, numeric, categorical = prepared_data

    preprocessor = build_preprocessor(
        numeric,
        categorical,
    )

    assert preprocessor is not None


# ---------------------------------------------------------
# MODEL DEFINITION TESTS
# ---------------------------------------------------------

def test_eight_models_defined():
    models = build_models()

    assert len(models) == 8


def test_expected_models_defined():
    models = build_models()

    expected = {
        "Ridge Regression",
        "Random Forest",
        "Extra Trees",
        "Voting Regressor",
        "Bagging Regressor",
        "AdaBoost Regressor",
        "Gradient Boosting",
        "HistGradientBoosting",
    }

    assert set(models.keys()) == expected


# ---------------------------------------------------------
# TRAINING OUTPUT TESTS
# ---------------------------------------------------------

def test_model_comparison_exists():
    file = OUTPUT_DIR / "ensemble_model_comparison.csv"

    assert file.exists()

    results = pd.read_csv(file)

    assert len(results) == 8


def test_summary_exists():
    file = OUTPUT_DIR / "ensemble_summary.json"

    assert file.exists()

    with open(file, encoding="utf-8") as stream:
        summary = json.load(stream)

    assert summary["target"] == TARGET
    assert summary["models_evaluated"] == 8
    assert summary["cross_validation_folds"] == 5


def test_best_model_exists():
    file = OUTPUT_DIR / "best_ensemble_model.joblib"

    assert file.exists()

    model = joblib.load(file)

    assert hasattr(model, "predict")


def test_all_models_exist():
    file = OUTPUT_DIR / "all_ensemble_models.joblib"

    assert file.exists()

    models = joblib.load(file)

    assert len(models) == 8


def test_best_model_is_gradient_boosting():
    with open(
        OUTPUT_DIR / "ensemble_summary.json",
        encoding="utf-8",
    ) as stream:
        summary = json.load(stream)

    assert summary["best_model"] == "Gradient Boosting"


# ---------------------------------------------------------
# METRIC TESTS
# ---------------------------------------------------------

def test_metrics_are_finite():
    results = pd.read_csv(
        OUTPUT_DIR / "ensemble_model_comparison.csv"
    )

    metric_columns = [
        "cv_rmse_mean",
        "cv_rmse_std",
        "test_rmse",
        "test_mae",
        "test_r2",
    ]

    assert np.isfinite(
        results[metric_columns].to_numpy()
    ).all()


def test_error_metrics_are_nonnegative():
    results = pd.read_csv(
        OUTPUT_DIR / "ensemble_model_comparison.csv"
    )

    assert (results["test_rmse"] >= 0).all()
    assert (results["test_mae"] >= 0).all()


def test_r2_metrics_are_valid():
    results = pd.read_csv(
        OUTPUT_DIR / "ensemble_model_comparison.csv"
    )

    assert (results["test_r2"] <= 1).all()


# ---------------------------------------------------------
# VISUALIZATION TESTS
# ---------------------------------------------------------

def test_four_visualizations_exist():
    expected = [
        "ensemble_rmse_comparison.png",
        "ensemble_mae_comparison.png",
        "ensemble_r2_comparison.png",
        "gradient_boosting_feature_importance.png",
    ]

    for filename in expected:
        assert (CHART_DIR / filename).exists()


def test_feature_importance_exists():
    file = OUTPUT_DIR / "gradient_boosting_feature_importance.csv"

    assert file.exists()

    importance = pd.read_csv(file)

    assert len(importance) == 15
    assert "feature" in importance.columns
    assert "importance" in importance.columns
    assert (importance["importance"] >= 0).all()


# ---------------------------------------------------------
# EXCEL REPORT TESTS
# ---------------------------------------------------------

def test_excel_report_exists():
    file = OUTPUT_DIR / "Day20_Ensemble_Learning_Report.xlsx"

    assert file.exists()


def test_excel_report_sheets():
    file = OUTPUT_DIR / "Day20_Ensemble_Learning_Report.xlsx"

    workbook = load_workbook(file, read_only=True)

    expected = {
        "Executive Summary",
        "Model Comparison",
        "Feature Importance",
        "Methodology",
        "Visualizations",
    }

    assert set(workbook.sheetnames) == expected

    workbook.close()


def test_excel_report_contains_model_rows():
    file = OUTPUT_DIR / "Day20_Ensemble_Learning_Report.xlsx"

    workbook = load_workbook(file, read_only=True)
    sheet = workbook["Model Comparison"]

    assert sheet.max_row == 9

    workbook.close()
