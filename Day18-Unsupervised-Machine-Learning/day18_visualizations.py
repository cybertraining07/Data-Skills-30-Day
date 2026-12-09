
"""Day 18: Clustering visualizations and business profiles."""

import joblib
import matplotlib.pyplot as plt
import pandas as pd

from pathlib import Path
from sklearn.cluster import DBSCAN
from sklearn.decomposition import PCA

from day18_clustering import (
    BASE_DIR,
    DATA_PATH,
    OUTPUT_DIR,
    load_and_prepare_data,
)


CHART_DIR = BASE_DIR / "charts"


def save_kmeans_visualizations(
    df,
    scaled_features,
    best_model,
    pca,
):
    """Create K-Means cluster plots and transaction profiles."""

    labels = best_model.predict(scaled_features)

    projected = pca.transform(scaled_features)

    plot_data = pd.DataFrame({
        "PC1": projected[:, 0],
        "PC2": projected[:, 1],
        "cluster": labels,
    })

    plt.figure(figsize=(11, 7))

    for cluster in sorted(plot_data["cluster"].unique()):
        subset = plot_data[plot_data["cluster"] == cluster]

        plt.scatter(
            subset["PC1"],
            subset["PC2"],
            label=f"Cluster {cluster}",
            alpha=0.55,
            s=18,
        )

    plt.title("K-Means Retail Transaction Clusters (PCA)")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_DIR / "kmeans_pca_clusters.png", dpi=160)
    plt.close()

    # Cluster sizes.
    cluster_sizes = pd.Series(labels).value_counts().sort_index()

    plt.figure(figsize=(9, 5))
    cluster_sizes.plot(kind="bar")
    plt.title("K-Means Transaction Distribution")
    plt.xlabel("Cluster")
    plt.ylabel("Number of Transactions")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "kmeans_cluster_sizes.png", dpi=160)
    plt.close()

    # Business profile: outcome variables are used only for interpretation.
    profile_data = df.copy()
    profile_data["cluster"] = labels

    numeric_columns = [
        "units",
        "unit_price",
        "discount_pct",
        "marketing_spend",
        "gross_revenue",
        "net_revenue",
        "cost",
        "profit",
        "delivery_days",
        "satisfaction_score",
        "is_returned",
    ]

    profiles = profile_data.groupby("cluster").agg(
        transaction_count=("order_id", "count"),
        **{
            f"average_{column}": (column, "mean")
            for column in numeric_columns
        },
    ).reset_index()

    profiles.to_csv(
        OUTPUT_DIR / "kmeans_cluster_business_profiles.csv",
        index=False,
    )

    # Categorical distribution by cluster.
    categorical_profiles = []

    for column in ["region", "customer_segment", "category"]:
        distribution = pd.crosstab(
            profile_data["cluster"],
            profile_data[column],
            normalize="index",
        ) * 100

        distribution = distribution.reset_index()
        distribution.insert(1, "feature", column)

        categorical_profiles.append(distribution)

    pd.concat(
        categorical_profiles,
        ignore_index=True,
    ).to_csv(
        OUTPUT_DIR / "kmeans_cluster_categorical_profiles.csv",
        index=False,
    )

    print("\nK-Means cluster business profiles:")
    print(profiles.round(2).to_string(index=False))

    return labels


def save_dbscan_visualizations(
    scaled_features,
    pca,
):
    """Re-run the best DBSCAN configuration and visualize its output."""

    model = DBSCAN(
        eps=2.0965,
        min_samples=15,
        metric="euclidean",
        n_jobs=-1,
    )

    labels = model.fit_predict(scaled_features)

    projected = pca.transform(scaled_features)

    plot_data = pd.DataFrame({
        "PC1": projected[:, 0],
        "PC2": projected[:, 1],
        "cluster": labels,
    })

    plt.figure(figsize=(11, 7))

    for cluster in sorted(plot_data["cluster"].unique()):
        subset = plot_data[plot_data["cluster"] == cluster]

        label = "Noise" if cluster == -1 else f"Cluster {cluster}"

        plt.scatter(
            subset["PC1"],
            subset["PC2"],
            label=label,
            alpha=0.5,
            s=16,
        )

    plt.title("DBSCAN Transaction Groups (PCA)")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.legend(
        bbox_to_anchor=(1.02, 1),
        loc="upper left",
        fontsize=7,
    )
    plt.tight_layout()
    plt.savefig(CHART_DIR / "dbscan_pca_clusters.png", dpi=160)
    plt.close()

    distribution = pd.Series(labels).value_counts().sort_index()

    plt.figure(figsize=(12, 5))
    distribution.plot(kind="bar")
    plt.title("DBSCAN Cluster and Noise Distribution")
    plt.xlabel("Cluster (-1 represents noise)")
    plt.ylabel("Number of Transactions")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "dbscan_cluster_distribution.png", dpi=160)
    plt.close()

    assignments = pd.DataFrame({
        "order_id": pd.read_csv(DATA_PATH)["order_id"],
        "dbscan_cluster": labels,
    })

    assignments.to_csv(
        OUTPUT_DIR / "dbscan_transaction_assignments.csv",
        index=False,
    )

    joblib.dump(
        model,
        OUTPUT_DIR / "best_dbscan_model.joblib",
    )

    print("\nDBSCAN distribution:")
    print(distribution.to_string())

    return labels


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 18 — CLUSTER VISUALIZATION AND BUSINESS PROFILES")
    print("=" * 65)

    df, features, scaled_features, scaler = load_and_prepare_data()

    kmeans = joblib.load(
        OUTPUT_DIR / "best_kmeans_model.joblib"
    )

    pca = PCA(n_components=2, random_state=42)
    pca.fit(scaled_features)

    kmeans_labels = save_kmeans_visualizations(
        df,
        scaled_features,
        kmeans,
        pca,
    )

    dbscan_labels = save_dbscan_visualizations(
        scaled_features,
        pca,
    )

    print("\nPCA combined explained variance: "
          f"{pca.explained_variance_ratio_.sum():.4%}")

    print("\nSaved charts:")
    for path in sorted(CHART_DIR.glob("*.png")):
        print(f"- {path.name}")

    print("\nSaved business profile files:")
    print("- kmeans_cluster_business_profiles.csv")
    print("- kmeans_cluster_categorical_profiles.csv")
    print("- dbscan_transaction_assignments.csv")

    print("\nVisualization and profiling complete.")


if __name__ == "__main__":
    main()
