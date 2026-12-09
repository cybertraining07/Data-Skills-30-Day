
"""Day 18: DBSCAN diagnostics, hierarchical clustering and PCA."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.cluster import AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, davies_bouldin_score
from sklearn.neighbors import NearestNeighbors

from day18_clustering import load_and_prepare_data, OUTPUT_DIR


def analyze_dbscan_distances(scaled_features):
    """Estimate useful DBSCAN epsilon values using k-nearest neighbors."""

    print("\n" + "=" * 65)
    print("DBSCAN DISTANCE DIAGNOSTICS")
    print("=" * 65)

    min_samples = 10

    neighbors = NearestNeighbors(n_neighbors=min_samples)
    neighbors.fit(scaled_features)

    distances, _ = neighbors.kneighbors(scaled_features)

    # Distance to the 10th nearest neighbor.
    k_distances = np.sort(distances[:, -1])

    percentiles = {
        str(p): float(np.percentile(k_distances, p))
        for p in [50, 60, 70, 75, 80, 85, 90, 95, 99]
    }

    for percentile, value in percentiles.items():
        print(f"{percentile}th percentile: {value:.4f}")

    return percentiles


def evaluate_hierarchical(scaled_features):
    """Compare Ward hierarchical clustering across cluster counts."""

    print("\n" + "=" * 65)
    print("HIERARCHICAL CLUSTERING")
    print("=" * 65)

    results = []
    models = {}

    for k in range(2, 9):
        model = AgglomerativeClustering(
            n_clusters=k,
            linkage="ward",
        )

        labels = model.fit_predict(scaled_features)

        silhouette = silhouette_score(scaled_features, labels)
        davies_bouldin = davies_bouldin_score(
            scaled_features,
            labels,
        )

        results.append({
            "algorithm": "Hierarchical Ward",
            "n_clusters": k,
            "silhouette_score": float(silhouette),
            "davies_bouldin_score": float(davies_bouldin),
        })

        models[k] = model

        print(
            f"K={k} | "
            f"Silhouette={silhouette:.4f} | "
            f"Davies-Bouldin={davies_bouldin:.4f}"
        )

    comparison = pd.DataFrame(results)

    comparison.to_csv(
        OUTPUT_DIR / "hierarchical_model_comparison.csv",
        index=False,
    )

    best_k = int(
        comparison.sort_values(
            "silhouette_score",
            ascending=False,
        ).iloc[0]["n_clusters"]
    )

    best_labels = models[best_k].fit_predict(scaled_features)

    return comparison, best_k, best_labels


def analyze_pca(scaled_features):
    """Reduce features to two dimensions and report explained variance."""

    print("\n" + "=" * 65)
    print("PRINCIPAL COMPONENT ANALYSIS")
    print("=" * 65)

    pca = PCA(n_components=2, random_state=42)

    transformed = pca.fit_transform(scaled_features)

    explained = pca.explained_variance_ratio_

    print(f"PC1 variance explained: {explained[0]:.4%}")
    print(f"PC2 variance explained: {explained[1]:.4%}")
    print(f"Combined variance explained: {explained.sum():.4%}")

    pca_data = pd.DataFrame(
        transformed,
        columns=["PC1", "PC2"],
    )

    pca_data.to_csv(
        OUTPUT_DIR / "pca_transaction_projection.csv",
        index=False,
    )

    return pca, pca_data


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 18 — ADVANCED CLUSTERING DIAGNOSTICS")
    print("=" * 65)

    df, features, scaled_features, scaler = load_and_prepare_data()

    print(f"Transactions: {len(df):,}")
    print(f"Features: {features.shape[1]}")

    dbscan_diagnostics = analyze_dbscan_distances(
        scaled_features
    )

    hierarchical_results, best_k, hierarchical_labels = (
        evaluate_hierarchical(scaled_features)
    )

    pca, pca_data = analyze_pca(scaled_features)

    summary = {
        "transactions": int(len(df)),
        "features": int(features.shape[1]),
        "dbscan_min_samples_diagnostic": 10,
        "dbscan_k_distance_percentiles": dbscan_diagnostics,
        "hierarchical_best_cluster_count": best_k,
        "hierarchical_silhouette": float(
            hierarchical_results.loc[
                hierarchical_results["n_clusters"] == best_k,
                "silhouette_score",
            ].iloc[0]
        ),
        "pca_pc1_explained_variance": float(
            pca.explained_variance_ratio_[0]
        ),
        "pca_pc2_explained_variance": float(
            pca.explained_variance_ratio_[1]
        ),
        "pca_total_explained_variance": float(
            pca.explained_variance_ratio_.sum()
        ),
    }

    with open(
        OUTPUT_DIR / "advanced_clustering_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 65)
    print("ADVANCED DIAGNOSTICS COMPLETE")
    print("=" * 65)
    print(f"Best hierarchical cluster count: {best_k}")
    print("Saved:")
    print("- hierarchical_model_comparison.csv")
    print("- pca_transaction_projection.csv")
    print("- advanced_clustering_summary.json")


if __name__ == "__main__":
    main()
