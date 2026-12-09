
"""Day 18: DBSCAN parameter experiments."""

import json

import numpy as np
import pandas as pd

from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score, davies_bouldin_score

from day18_clustering import load_and_prepare_data, OUTPUT_DIR


EPS_VALUES = [2.0965, 2.2064, 2.3390, 2.5307]
MIN_SAMPLES_VALUES = [5, 10, 15]


def evaluate_dbscan(scaled_features):
    """Evaluate DBSCAN settings and measure noise and cluster quality."""

    results = []
    experiment_number = 0

    for eps in EPS_VALUES:
        for min_samples in MIN_SAMPLES_VALUES:
            experiment_number += 1

            model = DBSCAN(
                eps=eps,
                min_samples=min_samples,
                metric="euclidean",
                n_jobs=-1,
            )

            labels = model.fit_predict(scaled_features)

            unique_labels = set(labels)
            cluster_labels = unique_labels - {-1}

            n_clusters = len(cluster_labels)
            noise_count = int(np.sum(labels == -1))
            noise_pct = noise_count / len(labels) * 100

            # Evaluate only non-noise observations.
            valid_mask = labels != -1
            valid_labels = labels[valid_mask]
            valid_data = scaled_features.loc[valid_mask]

            silhouette = None
            davies_bouldin = None

            if (
                n_clusters >= 2
                and len(valid_labels) > n_clusters
            ):
                silhouette = float(
                    silhouette_score(valid_data, valid_labels)
                )

                davies_bouldin = float(
                    davies_bouldin_score(valid_data, valid_labels)
                )

            result = {
                "experiment": experiment_number,
                "eps": eps,
                "min_samples": min_samples,
                "clusters": n_clusters,
                "noise_count": noise_count,
                "noise_percentage": round(noise_pct, 2),
                "silhouette_score": silhouette,
                "davies_bouldin_score": davies_bouldin,
            }

            results.append(result)

            print(
                f"Experiment {experiment_number:02d} | "
                f"eps={eps:.4f} | "
                f"min_samples={min_samples} | "
                f"clusters={n_clusters} | "
                f"noise={noise_pct:.2f}% | "
                f"silhouette={silhouette}"
            )

    return pd.DataFrame(results)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 18 — DBSCAN PARAMETER EXPERIMENTS")
    print("=" * 65)

    _, _, scaled_features, _ = load_and_prepare_data()

    results = evaluate_dbscan(scaled_features)

    output_path = OUTPUT_DIR / "dbscan_model_comparison.csv"
    results.to_csv(output_path, index=False)

    valid_results = results.dropna(subset=["silhouette_score"])

    if not valid_results.empty:
        best = valid_results.sort_values(
            "silhouette_score",
            ascending=False,
        ).iloc[0]

        summary = {
            "experiments": len(results),
            "valid_silhouette_experiments": len(valid_results),
            "best_experiment": int(best["experiment"]),
            "best_eps": float(best["eps"]),
            "best_min_samples": int(best["min_samples"]),
            "best_cluster_count": int(best["clusters"]),
            "best_noise_percentage": float(best["noise_percentage"]),
            "best_silhouette_score": float(best["silhouette_score"]),
            "best_davies_bouldin_score": float(
                best["davies_bouldin_score"]
            ),
        }

        print("\nBest valid silhouette result:")
        print(best.to_string())
    else:
        summary = {
            "experiments": len(results),
            "valid_silhouette_experiments": 0,
            "message": "No experiment produced at least two non-noise clusters.",
        }

        print("\nNo valid silhouette result was produced.")

    with open(
        OUTPUT_DIR / "dbscan_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("\nSaved:")
    print("- dbscan_model_comparison.csv")
    print("- dbscan_summary.json")

    print("\nDBSCAN experiments complete.")


if __name__ == "__main__":
    main()
