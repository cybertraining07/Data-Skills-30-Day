
"""
DAY 19 — AUTOMATED TEST SUITE
Model Optimization and Hyperparameter Tuning
"""

from pathlib import Path
import sys
import json

import joblib
import numpy as np
import pandas as pd
import pytest

# ---------------------------------------------------------
# PROJECT PATH CONFIGURATION
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

from day19_model_optimization import (
    load_data,
    prepare_features,
    build_preprocessor,
    RANDOM_STATE,
    TARGET,
)


# ---------------------------------------------------------
# TEST FIXTURES
# ---------------------------------------------------------

@pytest.fixture(scope="module")
def dataset():
    return load_data()


@pytest.fixture(scope="module")
def prepared_data(dataset):
    return prepare_features(dataset)


# ---------------------------------------------------------
# DATASET VALIDATION
# ---------------------------------------------------------

def test_dataset_shape(dataset):
    assert dataset.shape == (5000, 21)


def test_dataset_has_no_missing_values(dataset):
    assert dataset.isnull().sum().sum() == 0


def test_dataset_has_no_duplicate_rows(dataset):
    assert dataset.duplicated().sum() == 0


def test_target_exists(dataset):
    assert TARGET in dataset.columns


def test_target_values_are_valid(dataset):
    assert dataset[TARGET].notna().all()
    assert (dataset[TARGET] >= 0).all()


def test_feature_target_shapes(prepared_data):
    X, y, _, _ = prepared_data

    assert len(X) == 5000
    assert len(y) == 5000


def test_feature_count(prepared_data):
    X, _, _, _ = prepared_data

    assert X.shape[1] == 12


def test_target_not_in_features(prepared_data):
    X, _, _, _ = prepared_data

    assert TARGET not in X.columns


def test_leakage_columns_excluded(prepared_data):
    X, _, _, _ = prepared_data

    forbidden = {
        "gross_revenue",
        "cost",
        "profit",
        "delivery_days",
        "satisfaction_score",
        "is_returned",
        "order_id",
        "order_date",
    }

    assert forbidden.isdisjoint(X.columns)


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
# BASELINE MODEL OUTPUTS
# ---------------------------------------------------------

def test_baseline_comparison_exists():
    file = OUTPUT_DIR / "baseline_model_comparison.csv"

    assert file.exists()

    df = pd.read_csv(file)

    assert len(df) == 3


def test_baseline_model_exists():
    model_file = OUTPUT_DIR / "best_baseline_model.joblib"

    assert model_file.exists()

    model = joblib.load(model_file)

    assert hasattr(model, "predict")


# ---------------------------------------------------------
# HYPERPARAMETER OPTIMIZATION OUTPUTS
# ---------------------------------------------------------

def test_hyperparameter_results_exist():
    file = OUTPUT_DIR / "hyperparameter_tuning_results.csv"

    assert file.exists()

    df = pd.read_csv(file)

    assert len(df) == 2


def test_all_model_comparison():
    file = OUTPUT_DIR / "all_model_comparison.csv"

    assert file.exists()

    df = pd.read_csv(file)

    assert len(df) == 5


def test_best_optimized_model_exists():
    model_file = OUTPUT_DIR / "best_optimized_model.joblib"

    assert model_file.exists()

    model = joblib.load(model_file)

    assert hasattr(model, "predict")


def test_hyperparameter_summary():
    file = OUTPUT_DIR / "hyperparameter_summary.json"

    assert file.exists()

    with open(file, encoding="utf-8") as stream:
        summary = json.load(stream)

    assert summary["target"] == TARGET
    assert summary["cross_validation_folds"] == 3


def test_best_optimized_model_is_random_forest():
    with open(
        OUTPUT_DIR / "hyperparameter_summary.json",
        encoding="utf-8",
    ) as stream:
        summary = json.load(stream)

    assert (
        summary["best_optimized_model"]
        == "Optimized Random Forest"
    )


# ---------------------------------------------------------
# VISUALIZATION VALIDATION
# ---------------------------------------------------------

def test_visualizations_exist():
    expected = [
        "model_rmse_comparison.png",
        "model_mae_comparison.png",
        "model_r2_comparison.png",
        "random_forest_optimization_comparison.png",
    ]

    for filename in expected:
        assert (CHART_DIR / filename).exists()


# ---------------------------------------------------------
# EXCEL REPORT VALIDATION
# ---------------------------------------------------------

def test_excel_report():
    file = OUTPUT_DIR / "Day19_Model_Optimization_Report.xlsx"

    assert file.exists()

    workbook = pd.ExcelFile(file)

    assert len(workbook.sheet_names) == 8
    assert "Executive Summary" in workbook.sheet_names
    assert "Visualizations" in workbook.sheet_names


# ---------------------------------------------------------
# MODEL METRIC VALIDATION
# ---------------------------------------------------------

def test_results_have_valid_metrics():
    df = pd.read_csv(
        OUTPUT_DIR / "all_model_comparison.csv"
    )

    assert np.isfinite(df["test_rmse"]).all()
    assert np.isfinite(df["test_mae"]).all()
    assert np.isfinite(df["test_r2"]).all()

    assert (df["test_rmse"] >= 0).all()
    assert (df["test_mae"] >= 0).all()
    assert (df["test_r2"] <= 1).all()
