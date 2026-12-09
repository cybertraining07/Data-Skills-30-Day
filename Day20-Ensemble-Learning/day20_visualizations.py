
"""
DAY 20 — ENSEMBLE LEARNING VISUALIZATIONS
"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"


def load_results():
    results_file = OUTPUT_DIR / "ensemble_model_comparison.csv"
    model_file = OUTPUT_DIR / "best_ensemble_model.joblib"

    if not results_file.exists():
        raise FileNotFoundError(results_file)

    if not model_file.exists():
        raise FileNotFoundError(model_file)

    results = pd.read_csv(results_file)
    model = joblib.load(model_file)

    return results, model


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        CHART_DIR / filename,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()
    print(f"Created: {filename}")


def plot_rmse(results):
    data = results.sort_values("test_rmse")

    plt.figure(figsize=(12, 7))
    plt.barh(data["model"], data["test_rmse"])
    plt.gca().invert_yaxis()
    plt.xlabel("Test RMSE")
    plt.ylabel("Model")
    plt.title("Day20 — Ensemble Model RMSE Comparison")
    save_chart("ensemble_rmse_comparison.png")


def plot_mae(results):
    data = results.sort_values("test_mae")

    plt.figure(figsize=(12, 7))
    plt.barh(data["model"], data["test_mae"])
    plt.gca().invert_yaxis()
    plt.xlabel("Test MAE")
    plt.ylabel("Model")
    plt.title("Day20 — Ensemble Model MAE Comparison")
    save_chart("ensemble_mae_comparison.png")


def plot_r2(results):
    data = results.sort_values("test_r2", ascending=False)

    plt.figure(figsize=(12, 7))
    plt.barh(data["model"], data["test_r2"])
    plt.gca().invert_yaxis()
    plt.xlabel("Test R²")
    plt.ylabel("Model")
    plt.title("Day20 — Ensemble Model R² Comparison")
    save_chart("ensemble_r2_comparison.png")


def plot_feature_importance(model):
    fitted_preprocessor = model.named_steps["preprocessor"]
    fitted_estimator = model.named_steps["model"]

    if not hasattr(fitted_estimator, "feature_importances_"):
        raise ValueError(
            "The selected model does not expose feature_importances_."
        )

    feature_names = fitted_preprocessor.get_feature_names_out()
    importances = fitted_estimator.feature_importances_

    if len(feature_names) != len(importances):
        raise ValueError("Feature names and importance lengths do not match.")

    importance_df = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": importances,
        }
    ).sort_values(
        "importance",
        ascending=False,
    ).head(15)

    importance_df.to_csv(
        OUTPUT_DIR / "gradient_boosting_feature_importance.csv",
        index=False,
    )

    plt.figure(figsize=(12, 8))
    plt.barh(
        importance_df["feature"],
        importance_df["importance"],
    )
    plt.gca().invert_yaxis()
    plt.xlabel("Feature Importance")
    plt.ylabel("Feature")
    plt.title(
        "Day20 — Gradient Boosting Top 15 Feature Importances"
    )

    save_chart("gradient_boosting_feature_importance.png")

    print("\nTop 15 Feature Importances:")
    print(importance_df.to_string(index=False))


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("DAY 20 — VISUALIZATION GENERATION")
    print("=" * 60)

    results, best_model = load_results()

    plot_rmse(results)
    plot_mae(results)
    plot_r2(results)
    plot_feature_importance(best_model)

    print("\nTotal charts: 4")
    print("Visualization generation completed.")


if __name__ == "__main__":
    main()
