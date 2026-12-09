
"""Day 17: Retail Profit Prediction using Machine Learning."""

from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


warnings.filterwarnings("ignore", category=FutureWarning)

# ---------------------------------------------------------
# PROJECT CONFIGURATION
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "retail_business_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

RANDOM_STATE = 42
TARGET = "profit"

CATEGORICAL_FEATURES = [
    "region",
    "customer_segment",
    "category",
    "product",
]

NUMERICAL_FEATURES = [
    "units",
    "unit_price",
    "discount_pct",
    "marketing_spend",
    "order_month",
    "order_quarter",
    "order_weekday",
]

FEATURES = CATEGORICAL_FEATURES + NUMERICAL_FEATURES

EXCLUDED_COLUMNS = [
    "gross_revenue",
    "net_revenue",
    "cost",
    "delivery_days",
    "satisfaction_score",
    "is_returned",
]


# ---------------------------------------------------------
# DATA LOADING AND PREPARATION
# ---------------------------------------------------------

def load_and_prepare_data():
    """Load the retail dataset and prepare ML features."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    print("\nDATASET INFORMATION")
    print("-" * 55)
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    required_columns = [
        "order_date",
        "region",
        "customer_segment",
        "category",
        "product",
        "units",
        "unit_price",
        "discount_pct",
        "marketing_spend",
        TARGET,
    ]

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    # Convert dates before extracting date-related features.
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    # Engineer calendar features.
    df["order_month"] = df["order_date"].dt.month
    df["order_quarter"] = df["order_date"].dt.quarter
    df["order_weekday"] = df["order_date"].dt.day_of_week

    # Remove rows with missing required model information.
    df = df.dropna(
        subset=required_columns + [
            "order_month",
            "order_quarter",
            "order_weekday",
        ]
    ).copy()

    # Ensure numerical fields contain numeric values.
    for column in NUMERICAL_FEATURES + [TARGET]:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df = df.dropna(
        subset=FEATURES + [TARGET]
    ).copy()

    if df.empty:
        raise ValueError(
            "No usable records remain after data preparation."
        )

    X = df[FEATURES].copy()
    y = df[TARGET].copy()

    print(f"Usable records: {len(df):,}")
    print(f"Input features: {len(FEATURES)}")
    print(f"Prediction target: {TARGET}")

    print("\nFeatures used:")
    for feature in FEATURES:
        print(f" - {feature}")

    print("\nExcluded leakage/post-transaction columns:")
    for column in EXCLUDED_COLUMNS:
        if column in df.columns:
            print(f" - {column}")

    return X, y


# ---------------------------------------------------------
# PREPROCESSING
# ---------------------------------------------------------

def build_preprocessor():
    """Create numerical and categorical preprocessing."""

    numerical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="median")
            ),
            (
                "scaler",
                StandardScaler()
            ),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="most_frequent")
            ),
            (
                "encoder",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False
                )
            ),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numerical",
                numerical_pipeline,
                NUMERICAL_FEATURES,
            ),
            (
                "categorical",
                categorical_pipeline,
                CATEGORICAL_FEATURES,
            ),
        ],
        remainder="drop",
    )

    return preprocessor


# ---------------------------------------------------------
# MODEL TRAINING AND EVALUATION
# ---------------------------------------------------------

def evaluate_models(X_train, X_test, y_train, y_test):
    """Train and compare four regression models."""

    models = {
        "Dummy Baseline": DummyRegressor(
            strategy="mean"
        ),

        "Linear Regression": LinearRegression(),

        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            max_depth=None,
            min_samples_split=2,
            min_samples_leaf=1,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),

        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=150,
            learning_rate=0.05,
            max_depth=3,
            random_state=RANDOM_STATE,
        ),
    }

    results = []
    trained_models = {}
    prediction_results = {}

    for name, estimator in models.items():

        print(f"\nTraining: {name}")

        pipeline = Pipeline(
            steps=[
                ("preprocessor", build_preprocessor()),
                ("model", estimator),
            ]
        )

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        rmse = np.sqrt(
            mean_squared_error(y_test, predictions)
        )

        r2 = r2_score(
            y_test,
            predictions
        )

        results.append(
            {
                "Model": name,
                "MAE": mae,
                "RMSE": rmse,
                "R2": r2,
            }
        )

        trained_models[name] = pipeline

        prediction_results[name] = predictions

        print(
            f"MAE: {mae:.4f} | "
            f"RMSE: {rmse:.4f} | "
            f"R2: {r2:.4f}"
        )

    comparison = pd.DataFrame(results)

    comparison = comparison.sort_values(
        by="RMSE",
        ascending=True
    ).reset_index(drop=True)

    # Select the model with the lowest RMSE.
    best_model_name = comparison.iloc[0]["Model"]
    best_model = trained_models[best_model_name]

    best_predictions = prediction_results[
        best_model_name
    ]

    print("\nMODEL COMPARISON")
    print("-" * 65)
    print(comparison.to_string(index=False))

    print(f"\nBest model by RMSE: {best_model_name}")

    return (
        comparison,
        trained_models,
        best_model_name,
        best_model,
        best_predictions,
    )


# ---------------------------------------------------------
# FEATURE IMPORTANCE
# ---------------------------------------------------------

def save_feature_importance(
    best_model,
    X_test,
    y_test
):
    """Calculate permutation importance for the best model."""

    print("\nCalculating feature importance...")

    importance_result = permutation_importance(
        best_model,
        X_test,
        y_test,
        scoring="neg_root_mean_squared_error",
        n_repeats=5,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )

    importance_df = pd.DataFrame(
        {
            "Feature": X_test.columns,
            "Importance": importance_result.importances_mean,
            "Importance_Std": importance_result.importances_std,
        }
    )

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    ).reset_index(drop=True)

    importance_df.to_csv(
        OUTPUT_DIR / "feature_importance.csv",
        index=False
    )

    print("\nTOP FEATURE IMPORTANCE")
    print("-" * 55)
    print(importance_df.head(10).to_string(index=False))

    return importance_df


# ---------------------------------------------------------
# MAIN PIPELINE
# ---------------------------------------------------------

def main():

    print("\n" + "=" * 65)
    print("DAY 17 — RETAIL PROFIT PREDICTION")
    print("=" * 65)

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load and prepare data.
    X, y = load_and_prepare_data()

    # Split into training and testing datasets.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
    )

    print("\nTRAIN / TEST SPLIT")
    print("-" * 55)
    print(f"Training records: {len(X_train):,}")
    print(f"Testing records: {len(X_test):,}")

    # Train and evaluate all models.
    (
        comparison,
        trained_models,
        best_model_name,
        best_model,
        best_predictions,
    ) = evaluate_models(
        X_train,
        X_test,
        y_train,
        y_test,
    )

    # Save model comparison.
    comparison.to_csv(
        OUTPUT_DIR / "model_comparison.csv",
        index=False
    )

    # Save predictions from the best model.
    predictions_df = pd.DataFrame(
        {
            "actual_profit": y_test.to_numpy(),
            "predicted_profit": best_predictions,
        }
    )

    predictions_df["residual"] = (
        predictions_df["actual_profit"]
        - predictions_df["predicted_profit"]
    )

    predictions_df["absolute_error"] = (
        predictions_df["residual"].abs()
    )

    predictions_df.to_csv(
        OUTPUT_DIR / "test_predictions.csv",
        index=False
    )

    # Save the trained best model.
    joblib.dump(
        best_model,
        OUTPUT_DIR / "best_profit_prediction_model.joblib"
    )

    # Calculate feature importance.
    importance_df = save_feature_importance(
        best_model,
        X_test,
        y_test,
    )

    # Prepare model summary.
    best_metrics = comparison[
        comparison["Model"] == best_model_name
    ].iloc[0]

    summary = {
        "project": "Day 17 - Retail Profit Prediction",
        "target": TARGET,
        "best_model": best_model_name,
        "records": int(len(X)),
        "training_records": int(len(X_train)),
        "testing_records": int(len(X_test)),
        "feature_count": int(len(FEATURES)),
        "features": FEATURES,
        "excluded_columns": EXCLUDED_COLUMNS,
        "models_evaluated": comparison[
            "Model"
        ].tolist(),
        "best_model_metrics": {
            "MAE": float(best_metrics["MAE"]),
            "RMSE": float(best_metrics["RMSE"]),
            "R2": float(best_metrics["R2"]),
        },
        "top_features": importance_df.head(5)[
            "Feature"
        ].tolist(),
        "random_state": RANDOM_STATE,
    }

    with open(
        OUTPUT_DIR / "model_summary.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            summary,
            file,
            indent=4
        )

    print("\nOUTPUT FILES GENERATED")
    print("-" * 55)

    expected_outputs = [
        "model_comparison.csv",
        "test_predictions.csv",
        "feature_importance.csv",
        "best_profit_prediction_model.joblib",
        "model_summary.json",
    ]

    for filename in expected_outputs:
        output_path = OUTPUT_DIR / filename
        print(f"{filename}: {output_path.stat().st_size:,} bytes")

    print("\n" + "=" * 65)
    print("DAY 17 MODEL TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
