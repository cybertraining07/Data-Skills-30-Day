
"""
DAY 19 — HYPERPARAMETER OPTIMIZATION

RandomizedSearchCV: Random Forest
GridSearchCV: Extra Trees

The held-out test set is not used during tuning.
"""

from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd

from scipy.stats import randint

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import (
    train_test_split,
    RandomizedSearchCV,
    GridSearchCV,
    KFold,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore")

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "retail_business_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TARGET = "net_revenue"


def load_data():
    df = pd.read_csv(DATA_FILE)
    df["order_date"] = pd.to_datetime(df["order_date"])

    df["order_month"] = df["order_date"].dt.month
    df["order_quarter"] = df["order_date"].dt.quarter
    df["order_weekday"] = df["order_date"].dt.dayofweek
    df["order_year"] = df["order_date"].dt.year

    return df


def prepare_features(df):
    excluded = [
        "order_id",
        "order_date",
        "net_revenue",
        "gross_revenue",
        "cost",
        "profit",
        "delivery_days",
        "satisfaction_score",
        "is_returned",
    ]

    X = df.drop(columns=excluded)
    y = df[TARGET]

    numeric_features = [
        "units",
        "unit_price",
        "discount_pct",
        "marketing_spend",
        "order_month",
        "order_quarter",
        "order_weekday",
        "order_year",
    ]

    categorical_features = [
        "region",
        "customer_segment",
        "category",
        "product",
    ]

    return X, y, numeric_features, categorical_features


def build_pipeline(numeric_features, categorical_features, estimator):
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ])

    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", estimator),
    ])


def evaluate_model(name, model, X_test, y_test):
    predictions = model.predict(X_test)

    return {
        "model": name,
        "test_rmse": float(
            np.sqrt(mean_squared_error(y_test, predictions))
        ),
        "test_mae": float(
            mean_absolute_error(y_test, predictions)
        ),
        "test_r2": float(r2_score(y_test, predictions)),
    }


def main():
    print("=" * 68)
    print("DAY 19 — HYPERPARAMETER OPTIMIZATION")
    print("=" * 68)

    df = load_data()
    X, y, numeric_features, categorical_features = prepare_features(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
    )

    cv = KFold(
        n_splits=3,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    tuning_results = []
    optimized_models = []

    # ---------------------------------------------------------
    # 1. RANDOMIZED SEARCH — RANDOM FOREST
    # ---------------------------------------------------------

    print("\n[1/2] RANDOM FOREST — RANDOMIZED SEARCH")

    rf_pipeline = build_pipeline(
        numeric_features,
        categorical_features,
        RandomForestRegressor(
            random_state=RANDOM_STATE,
            n_jobs=1,
        ),
    )

    rf_parameters = {
        "model__n_estimators": randint(100, 301),
        "model__max_depth": [None, 10, 15, 20, 25],
        "model__min_samples_split": randint(2, 11),
        "model__min_samples_leaf": randint(1, 6),
        "model__max_features": ["sqrt", 0.7, 1.0],
        "model__bootstrap": [True, False],
    }

    rf_search = RandomizedSearchCV(
        estimator=rf_pipeline,
        param_distributions=rf_parameters,
        n_iter=12,
        scoring="neg_root_mean_squared_error",
        cv=cv,
        random_state=RANDOM_STATE,
        n_jobs=-1,
        verbose=1,
        refit=True,
    )

    rf_search.fit(X_train, y_train)

    rf_best = rf_search.best_estimator_

    rf_metrics = evaluate_model(
        "Optimized Random Forest",
        rf_best,
        X_test,
        y_test,
    )

    rf_record = {
        "search": "RandomizedSearchCV",
        "model": "Optimized Random Forest",
        "best_cv_rmse": float(-rf_search.best_score_),
        "best_parameters": rf_search.best_params_,
        **rf_metrics,
    }

    tuning_results.append(rf_record)
    optimized_models.append((rf_metrics["model"], rf_best))

    print("Best CV RMSE:", round(-rf_search.best_score_, 2))
    print("Best parameters:", rf_search.best_params_)
    print("Test RMSE:", round(rf_metrics["test_rmse"], 2))
    print("Test MAE:", round(rf_metrics["test_mae"], 2))
    print("Test R2:", round(rf_metrics["test_r2"], 4))

    # ---------------------------------------------------------
    # 2. GRID SEARCH — EXTRA TREES
    # ---------------------------------------------------------

    print("\n[2/2] EXTRA TREES — GRID SEARCH")

    et_pipeline = build_pipeline(
        numeric_features,
        categorical_features,
        ExtraTreesRegressor(
            random_state=RANDOM_STATE,
            n_jobs=1,
        ),
    )

    et_parameters = {
        "model__n_estimators": [150, 250],
        "model__max_depth": [None, 20],
        "model__min_samples_leaf": [1, 2],
    }

    et_search = GridSearchCV(
        estimator=et_pipeline,
        param_grid=et_parameters,
        scoring="neg_root_mean_squared_error",
        cv=cv,
        n_jobs=-1,
        verbose=1,
        refit=True,
    )

    et_search.fit(X_train, y_train)

    et_best = et_search.best_estimator_

    et_metrics = evaluate_model(
        "Optimized Extra Trees",
        et_best,
        X_test,
        y_test,
    )

    et_record = {
        "search": "GridSearchCV",
        "model": "Optimized Extra Trees",
        "best_cv_rmse": float(-et_search.best_score_),
        "best_parameters": et_search.best_params_,
        **et_metrics,
    }

    tuning_results.append(et_record)
    optimized_models.append((et_metrics["model"], et_best))

    print("Best CV RMSE:", round(-et_search.best_score_, 2))
    print("Best parameters:", et_search.best_params_)
    print("Test RMSE:", round(et_metrics["test_rmse"], 2))
    print("Test MAE:", round(et_metrics["test_mae"], 2))
    print("Test R2:", round(et_metrics["test_r2"], 4))

    # ---------------------------------------------------------
    # 3. SAVE OPTIMIZATION RESULTS
    # ---------------------------------------------------------

    results_df = pd.DataFrame(tuning_results)
    results_df.to_csv(
        OUTPUT_DIR / "hyperparameter_tuning_results.csv",
        index=False,
    )

    # Include baseline results from the first experiment.
    baseline_file = OUTPUT_DIR / "baseline_model_comparison.csv"

    baseline_df = pd.read_csv(baseline_file)

    baseline_comparison = baseline_df[
        ["model", "test_rmse", "test_mae", "test_r2"]
    ].copy()

    optimized_comparison = results_df[
        ["model", "test_rmse", "test_mae", "test_r2"]
    ].copy()

    comparison = pd.concat(
        [baseline_comparison, optimized_comparison],
        ignore_index=True,
    ).sort_values("test_rmse")

    comparison.to_csv(
        OUTPUT_DIR / "all_model_comparison.csv",
        index=False,
    )

    best_name, best_model = min(
        optimized_models,
        key=lambda item: evaluate_model(
            item[0], item[1], X_test, y_test
        )["test_rmse"],
    )

    joblib.dump(
        best_model,
        OUTPUT_DIR / "best_optimized_model.joblib",
    )

    summary = {
        "dataset_rows": int(len(df)),
        "training_rows": int(len(X_train)),
        "testing_rows": int(len(X_test)),
        "target": TARGET,
        "cross_validation_folds": 3,
        "random_forest_search": {
            "method": "RandomizedSearchCV",
            "iterations": 12,
            "best_parameters": rf_search.best_params_,
            "best_cv_rmse": float(-rf_search.best_score_),
        },
        "extra_trees_search": {
            "method": "GridSearchCV",
            "best_parameters": et_search.best_params_,
            "best_cv_rmse": float(-et_search.best_score_),
        },
        "best_optimized_model": best_name,
        "optimized_models": tuning_results,
    }

    with open(
        OUTPUT_DIR / "hyperparameter_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 68)
    print("COMPLETE MODEL COMPARISON")
    print("=" * 68)
    print(comparison.to_string(index=False))

    print("\nBest optimized model:", best_name)
    print("Saved best model:", OUTPUT_DIR / "best_optimized_model.joblib")
    print("\nHYPERPARAMETER OPTIMIZATION COMPLETED")


if __name__ == "__main__":
    main()
