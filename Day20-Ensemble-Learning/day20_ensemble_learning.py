
"""
DAY 20 — ENSEMBLE LEARNING
Compare individual and ensemble regression models.

Models:
1. Ridge Regression
2. Random Forest
3. Extra Trees
4. Voting Regressor
5. Bagging Regressor
6. AdaBoost Regressor
7. Gradient Boosting Regressor
8. HistGradientBoosting Regressor
"""

from sklearn.tree import DecisionTreeRegressor
from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import (
    AdaBoostRegressor,
    BaggingRegressor,
    ExtraTreesRegressor,
    GradientBoostingRegressor,
    HistGradientBoostingRegressor,
    RandomForestRegressor,
    VotingRegressor,
)
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import (
    KFold,
    cross_val_score,
    train_test_split,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore", category=FutureWarning)

# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

DATA_FILE = DATA_DIR / "retail_business_data.csv"

RANDOM_STATE = 42
TARGET = "net_revenue"
TEST_SIZE = 0.20
CV_FOLDS = 5


# ---------------------------------------------------------
# DATA LOADING
# ---------------------------------------------------------

def load_data():
    """Load data and create date-based features."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(DATA_FILE)

    df = pd.read_csv(DATA_FILE)

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="raise",
    )

    df["order_month"] = df["order_date"].dt.month
    df["order_quarter"] = df["order_date"].dt.quarter
    df["order_weekday"] = df["order_date"].dt.day_of_week
    df["order_year"] = df["order_date"].dt.year

    return df


# ---------------------------------------------------------
# FEATURE ENGINEERING
# ---------------------------------------------------------

def prepare_features(df):
    """Separate model inputs and target without leakage."""

    excluded_columns = [
        "order_id",
        "order_date",
        TARGET,
        "gross_revenue",
        "cost",
        "profit",
        "delivery_days",
        "satisfaction_score",
        "is_returned",
    ]

    X = df.drop(
        columns=excluded_columns,
        errors="ignore",
    ).copy()

    y = df[TARGET].copy()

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


# ---------------------------------------------------------
# PREPROCESSING
# ---------------------------------------------------------

def build_preprocessor(numeric_features, categorical_features):

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            (
                "onehot",
                OneHotEncoder(handle_unknown="ignore"),
            ),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_features),
            (
                "categorical",
                categorical_pipeline,
                categorical_features,
            ),
        ]
    )


# ---------------------------------------------------------
# MODEL DEFINITIONS
# ---------------------------------------------------------

def build_models():

    ridge = Ridge(alpha=1.0)

    random_forest = RandomForestRegressor(
        n_estimators=150,
        max_depth=None,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )

    extra_trees = ExtraTreesRegressor(
        n_estimators=150,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )

    voting = VotingRegressor(
        estimators=[
            (
                "random_forest",
                RandomForestRegressor(
                    n_estimators=120,
                    random_state=RANDOM_STATE,
                    n_jobs=-1,
                ),
            ),
            (
                "extra_trees",
                ExtraTreesRegressor(
                    n_estimators=120,
                    random_state=RANDOM_STATE,
                    n_jobs=-1,
                ),
            ),
            (
                "gradient_boosting",
                GradientBoostingRegressor(
                    n_estimators=100,
                    learning_rate=0.05,
                    max_depth=3,
                    random_state=RANDOM_STATE,
                ),
            ),
        ],
        n_jobs=-1,
    )

    bagging = BaggingRegressor(
        estimator=DecisionTreeRegressor(
            max_depth=None,
            random_state=RANDOM_STATE,
        ),
        n_estimators=100,
        max_samples=0.8,
        max_features=0.8,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )

    adaboost = AdaBoostRegressor(
        n_estimators=100,
        learning_rate=0.05,
        random_state=RANDOM_STATE,
    )

    gradient_boosting = GradientBoostingRegressor(
        n_estimators=150,
        learning_rate=0.05,
        max_depth=3,
        loss="squared_error",
        random_state=RANDOM_STATE,
    )

    histogram_gradient_boosting = HistGradientBoostingRegressor(
        max_iter=150,
        learning_rate=0.08,
        max_leaf_nodes=31,
        l2_regularization=1.0,
        random_state=RANDOM_STATE,
    )

    return {
        "Ridge Regression": ridge,
        "Random Forest": random_forest,
        "Extra Trees": extra_trees,
        "Voting Regressor": voting,
        "Bagging Regressor": bagging,
        "AdaBoost Regressor": adaboost,
        "Gradient Boosting": gradient_boosting,
        "HistGradientBoosting": histogram_gradient_boosting,
    }


# ---------------------------------------------------------
# TRAINING AND EVALUATION
# ---------------------------------------------------------

def train_and_evaluate():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 20 — ENSEMBLE LEARNING")
    print("=" * 65)

    df = load_data()

    X, y, numeric_features, categorical_features = (
        prepare_features(df)
    )

    print(f"Dataset records: {len(df):,}")
    print(f"Feature columns: {X.shape[1]}")
    print(f"Target: {TARGET}")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )

    print(f"Training records: {len(X_train):,}")
    print(f"Testing records: {len(X_test):,}")

    preprocessor = build_preprocessor(
        numeric_features,
        categorical_features,
    )

    models = build_models()

    cv = KFold(
        n_splits=CV_FOLDS,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    results = []
    fitted_models = {}

    for model_name, estimator in models.items():

        print("\n" + "-" * 55)
        print(f"Training: {model_name}")
        print("-" * 55)

        pipeline = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                ("model", estimator),
            ]
        )

        cv_scores = cross_val_score(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring="neg_root_mean_squared_error",
            n_jobs=1,
        )

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)

        rmse = np.sqrt(
            mean_squared_error(y_test, predictions)
        )

        mae = mean_absolute_error(
            y_test,
            predictions,
        )

        r2 = r2_score(
            y_test,
            predictions,
        )

        cv_rmse = -cv_scores

        results.append(
            {
                "model": model_name,
                "cv_rmse_mean": cv_rmse.mean(),
                "cv_rmse_std": cv_rmse.std(),
                "test_rmse": rmse,
                "test_mae": mae,
                "test_r2": r2,
            }
        )

        fitted_models[model_name] = pipeline

        print(f"CV RMSE: {cv_rmse.mean():.2f}")
        print(f"Test RMSE: {rmse:.2f}")
        print(f"Test MAE: {mae:.2f}")
        print(f"Test R2: {r2:.4f}")

    results_df = pd.DataFrame(results).sort_values(
        "test_rmse"
    ).reset_index(drop=True)

    results_df.to_csv(
        OUTPUT_DIR / "ensemble_model_comparison.csv",
        index=False,
    )

    best_model_name = results_df.iloc[0]["model"]
    best_model = fitted_models[best_model_name]

    joblib.dump(
        best_model,
        OUTPUT_DIR / "best_ensemble_model.joblib",
    )

    joblib.dump(
        fitted_models,
        OUTPUT_DIR / "all_ensemble_models.joblib",
    )

    summary = {
        "project": "Day 20 - Ensemble Learning",
        "target": TARGET,
        "dataset_rows": len(df),
        "feature_count": X.shape[1],
        "training_records": len(X_train),
        "testing_records": len(X_test),
        "cross_validation_folds": CV_FOLDS,
        "best_model": best_model_name,
        "best_test_rmse": float(
            results_df.iloc[0]["test_rmse"]
        ),
        "best_test_mae": float(
            results_df.iloc[0]["test_mae"]
        ),
        "best_test_r2": float(
            results_df.iloc[0]["test_r2"]
        ),
        "models_evaluated": len(results_df),
    }

    with open(
        OUTPUT_DIR / "ensemble_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 65)
    print("ENSEMBLE MODEL COMPARISON")
    print("=" * 65)

    print(
        results_df.to_string(
            index=False,
            float_format=lambda value: f"{value:.4f}",
        )
    )

    print(f"\nBest ensemble model: {best_model_name}")
    print(f"Best test RMSE: {summary['best_test_rmse']:.2f}")

    print("\nResults saved to:", OUTPUT_DIR)

    return results_df, summary


if __name__ == "__main__":
    train_and_evaluate()
