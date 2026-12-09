
"""
DAY 19 — MODEL OPTIMIZATION
Baseline regression and hyperparameter tuning.
"""

from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import (
    train_test_split,
    cross_validate,
    KFold,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

DATA_FILE = DATA_DIR / "retail_business_data.csv"
RANDOM_STATE = 42
TARGET = "net_revenue"


def load_data():
    df = pd.read_csv(DATA_FILE)
    df["order_date"] = pd.to_datetime(df["order_date"])

    df["order_month"] = df["order_date"].dt.month
    df["order_quarter"] = df["order_date"].dt.quarter
    df["order_weekday"] = df["order_date"].dt.day_of_week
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


def build_preprocessor(numeric_features, categorical_features):
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    return ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ])


def evaluate_model(name, model, X_train, X_test, y_train, y_test):
    cv = KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

    cv_results = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring={
            "rmse": "neg_root_mean_squared_error",
            "mae": "neg_mean_absolute_error",
            "r2": "r2",
        },
        n_jobs=-1,
    )

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    results = {
        "model": name,
        "cv_rmse_mean": float(-cv_results["test_rmse"].mean()),
        "cv_rmse_std": float(cv_results["test_rmse"].std()),
        "cv_mae_mean": float(-cv_results["test_mae"].mean()),
        "cv_r2_mean": float(cv_results["test_r2"].mean()),
        "test_rmse": float(
            np.sqrt(mean_squared_error(y_test, predictions))
        ),
        "test_mae": float(
            mean_absolute_error(y_test, predictions)
        ),
        "test_r2": float(r2_score(y_test, predictions)),
    }

    return model, results


def main():
    print("=" * 65)
    print("DAY 19 — BASELINE MACHINE LEARNING")
    print("=" * 65)

    df = load_data()
    X, y, numeric_features, categorical_features = prepare_features(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
    )

    print(f"Dataset rows: {len(df):,}")
    print(f"Feature columns: {X.shape[1]}")
    print(f"Training records: {len(X_train):,}")
    print(f"Testing records: {len(X_test):,}")
    print(f"Target: {TARGET}")

    preprocessor = build_preprocessor(
        numeric_features,
        categorical_features,
    )

    models = {
        "Ridge Regression": Ridge(alpha=1.0),
        "Random Forest": RandomForestRegressor(
            n_estimators=150,
            max_depth=None,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "Extra Trees": ExtraTreesRegressor(
            n_estimators=150,
            max_depth=None,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
    }

    results = []
    fitted_models = {}

    for name, estimator in models.items():
        print(f"\nEvaluating {name}...")

        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("model", estimator),
        ])

        fitted_model, metrics = evaluate_model(
            name,
            pipeline,
            X_train,
            X_test,
            y_train,
            y_test,
        )

        results.append(metrics)
        fitted_models[name] = fitted_model

        print(f"CV RMSE: {metrics['cv_rmse_mean']:.2f}")
        print(f"Test RMSE: {metrics['test_rmse']:.2f}")
        print(f"Test MAE: {metrics['test_mae']:.2f}")
        print(f"Test R2: {metrics['test_r2']:.4f}")

    results_df = pd.DataFrame(results).sort_values("test_rmse")

    results_df.to_csv(
        OUTPUT_DIR / "baseline_model_comparison.csv",
        index=False,
    )

    best_name = results_df.iloc[0]["model"]
    joblib.dump(
        fitted_models[best_name],
        OUTPUT_DIR / "best_baseline_model.joblib",
    )

    summary = {
        "dataset_rows": int(len(df)),
        "feature_count": int(X.shape[1]),
        "target": TARGET,
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
        "best_baseline_model": best_name,
        "results": results,
    }

    with open(
        OUTPUT_DIR / "baseline_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 65)
    print("BASELINE MODEL COMPARISON")
    print("=" * 65)
    print(results_df.to_string(index=False))
    print(f"\nBest baseline model: {best_name}")
    print(f"Results saved to: {OUTPUT_DIR}")
    print("\nBASELINE EXPERIMENT COMPLETED")


if __name__ == "__main__":
    main()
