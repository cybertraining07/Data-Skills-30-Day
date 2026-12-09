
"""Day 18: Retail transaction clustering and K-Means evaluation."""

from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score
from sklearn.preprocessing import StandardScaler


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "retail_business_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

NUMERIC_FEATURES = [
    "units",
    "unit_price",
    "discount_pct",
    "marketing_spend",
]

CATEGORICAL_FEATURES = [
    "region",
    "customer_segment",
    "category",
]

RANDOM_STATE = 42


def load_and_prepare_data():
    """Load transactions and prepare leakage-conscious clustering features."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    required = (
        NUMERIC_FEATURES
        + CATEGORICAL_FEATURES
        + ["order_date", "order_id"]
    )

    missing_columns = [col for col in required if col not in df.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df.empty:
        raise ValueError("Dataset is empty.")

    if df[required].isnull().any().any():
        raise ValueError("Required clustering fields contain missing values.")

    dates = pd.to_datetime(df["order_date"], errors="coerce")

    if dates.isnull().any():
        raise ValueError("Some order dates could not be parsed.")

    features = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES].copy()

    features["order_month"] = dates.dt.month
    features["order_quarter"] = dates.dt.quarter
    features["order_weekday"] = dates.dt.day_of_week

    # One-hot encode categorical variables.
    features = pd.get_dummies(
        features,
        columns=CATEGORICAL_FEATURES,
        dtype=float,
    )

    if not np.isfinite(features.to_numpy(dtype=float)).all():
        raise ValueError("Feature matrix contains non-finite values.")

    scaler = StandardScaler()
    scaled_array = scaler.fit_transform(features)

    scaled_features = pd.DataFrame(
        scaled_array,
        columns=features.columns,
        index=df.index,
    )

    return df, features, scaled_features, scaler


def evaluate_kmeans(scaled_features):
    """Compare K-Means models using internal clustering metrics."""

    results = []
    models = {}

    for k in range(2, 9):
        model = KMeans(
            n_clusters=k,
            random_state=RANDOM_STATE,
            n_init=20,
            max_iter=500,
        )

        labels = model.fit_predict(scaled_features)

        silhouette = silhouette_score(scaled_features, labels)
        davies_bouldin = davies_bouldin_score(scaled_features, labels)

        results.append({
            "n_clusters": k,
            "inertia": float(model.inertia_),
            "silhouette_score": float(silhouette),
            "davies_bouldin_score": float(davies_bouldin),
        })

        models[k] = model

        print(
            f"K={k} | "
            f"Silhouette={silhouette:.4f} | "
            f"Davies-Bouldin={davies_bouldin:.4f} | "
            f"Inertia={model.inertia_:.2f}"
        )

    comparison = pd.DataFrame(results)

    # Highest silhouette score is the initial selection criterion.
    best_k = int(
        comparison.sort_values(
            "silhouette_score",
            ascending=False,
        ).iloc[0]["n_clusters"]
    )

    return comparison, models, best_k


def run_clustering():
    """Run the complete initial K-Means workflow."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 18 — RETAIL TRANSACTION CLUSTERING")
    print("=" * 65)

    df, features, scaled_features, scaler = load_and_prepare_data()

    print(f"\nDataset rows: {len(df):,}")
    print(f"Clustering features: {features.shape[1]}")
    print(f"Missing feature values: {features.isnull().sum().sum()}")

    comparison, models, best_k = evaluate_kmeans(scaled_features)

    best_model = models[best_k]
    labels = best_model.predict(scaled_features)

    clustered_data = df.copy()
    clustered_data["cluster"] = labels

    comparison.to_csv(
        OUTPUT_DIR / "kmeans_model_comparison.csv",
        index=False,
    )

    clustered_data.to_csv(
        OUTPUT_DIR / "transaction_cluster_assignments.csv",
        index=False,
    )

    joblib.dump(
        best_model,
        OUTPUT_DIR / "best_kmeans_model.joblib",
    )

    joblib.dump(
        scaler,
        OUTPUT_DIR / "feature_scaler.joblib",
    )

    summary = {
        "project": "Day 18 Retail Transaction Clustering",
        "dataset_rows": int(len(df)),
        "feature_count": int(features.shape[1]),
        "tested_cluster_counts": list(range(2, 9)),
        "selected_cluster_count": best_k,
        "silhouette_score": float(
            comparison.loc[
                comparison["n_clusters"] == best_k,
                "silhouette_score",
            ].iloc[0]
        ),
        "davies_bouldin_score": float(
            comparison.loc[
                comparison["n_clusters"] == best_k,
                "davies_bouldin_score",
            ].iloc[0]
        ),
        "random_state": RANDOM_STATE,
        "excluded_fields": [
            "order_id",
            "order_date",
            "gross_revenue",
            "net_revenue",
            "cost",
            "profit",
            "delivery_days",
            "satisfaction_score",
            "is_returned",
        ],
    }

    with open(
        OUTPUT_DIR / "clustering_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 65)
    print("K-MEANS CLUSTERING COMPLETE")
    print("=" * 65)
    print(f"Selected clusters: {best_k}")
    print(f"Transactions clustered: {len(clustered_data):,}")
    print("\nCluster sizes:")
    print(clustered_data["cluster"].value_counts().sort_index())

    print("\nSaved outputs:")
    print("- kmeans_model_comparison.csv")
    print("- transaction_cluster_assignments.csv")
    print("- best_kmeans_model.joblib")
    print("- feature_scaler.joblib")
    print("- clustering_summary.json")

    return clustered_data, comparison, best_model


if __name__ == "__main__":
    run_clustering()
