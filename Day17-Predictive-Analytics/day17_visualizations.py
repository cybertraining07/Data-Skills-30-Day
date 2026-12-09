
"""
Day 17 - Predictive Analytics Visualizations
Creates model evaluation and feature importance charts.
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)


def find_column(df, candidates, description):
    """Find a column using case-insensitive candidate names."""
    lookup = {str(col).strip().lower(): col for col in df.columns}

    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]

    raise ValueError(
        f"Could not find {description}. "
        f"Available columns: {list(df.columns)}"
    )


def save_chart(filename):
    """Save the current chart and close its figure."""
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {filename}")


def main():
    comparison = pd.read_csv(OUTPUT_DIR / "model_comparison.csv")
    predictions = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")
    importance = pd.read_csv(OUTPUT_DIR / "feature_importance.csv")

    # ---------------------------------------------------------
    # 1. Model performance comparison
    # ---------------------------------------------------------
    model_col = find_column(
        comparison,
        ["Model", "model_name", "model"],
        "model name column",
    )
    mae_col = find_column(comparison, ["MAE"], "MAE column")
    rmse_col = find_column(comparison, ["RMSE"], "RMSE column")
    r2_col = find_column(
        comparison,
        ["R2", "R_squared", "r_squared"],
        "R-squared column",
    )

    comparison = comparison.sort_values(mae_col)

    plt.figure(figsize=(10, 6))
    x = range(len(comparison))
    width = 0.36

    plt.bar(
        [i - width / 2 for i in x],
        comparison[mae_col],
        width,
        label="MAE",
    )
    plt.bar(
        [i + width / 2 for i in x],
        comparison[rmse_col],
        width,
        label="RMSE",
    )

    plt.xticks(list(x), comparison[model_col], rotation=15, ha="right")
    plt.ylabel("Prediction error ($)")
    plt.title("Day 17 - Model Error Comparison")
    plt.legend()
    save_chart("model_error_comparison.png")

    # ---------------------------------------------------------
    # 2. Model R-squared comparison
    # ---------------------------------------------------------
    plt.figure(figsize=(9, 5))
    plt.bar(comparison[model_col], comparison[r2_col])
    plt.axhline(0, linewidth=1)
    plt.ylabel("R-squared")
    plt.title("Day 17 - Model R-squared Comparison")
    plt.xticks(rotation=15, ha="right")
    save_chart("model_r2_comparison.png")

    # ---------------------------------------------------------
    # 3. Actual versus predicted profit
    # ---------------------------------------------------------
    actual_col = find_column(
        predictions,
        ["actual_profit", "actual", "y_true", "actual_value"],
        "actual profit column",
    )
    predicted_col = find_column(
        predictions,
        ["predicted_profit", "predicted", "y_pred", "predicted_value"],
        "predicted profit column",
    )

    actual = predictions[actual_col]
    predicted = predictions[predicted_col]

    plt.figure(figsize=(8, 7))
    plt.scatter(actual, predicted, alpha=0.45)

    minimum = min(actual.min(), predicted.min())
    maximum = max(actual.max(), predicted.max())

    plt.plot(
        [minimum, maximum],
        [minimum, maximum],
        linestyle="--",
        label="Perfect prediction",
    )

    plt.xlabel("Actual profit ($)")
    plt.ylabel("Predicted profit ($)")
    plt.title("Day 17 - Actual vs Predicted Profit")
    plt.legend()
    save_chart("actual_vs_predicted_profit.png")

    # ---------------------------------------------------------
    # 4. Prediction residual distribution
    # ---------------------------------------------------------
    residuals = actual - predicted

    plt.figure(figsize=(9, 5))
    plt.hist(residuals, bins=35, edgecolor="black")
    plt.axvline(0, linestyle="--", label="Zero error")
    plt.xlabel("Residual: Actual profit - Predicted profit ($)")
    plt.ylabel("Number of orders")
    plt.title("Day 17 - Prediction Residual Distribution")
    plt.legend()
    save_chart("prediction_residual_distribution.png")

    # ---------------------------------------------------------
    # 5. Feature importance
    # ---------------------------------------------------------
    feature_col = find_column(
        importance,
        ["Feature", "feature_name"],
        "feature name column",
    )
    importance_col = find_column(
        importance,
        ["Importance", "importance"],
        "importance score column",
    )

    top_features = importance.nlargest(10, importance_col)
    top_features = top_features.sort_values(importance_col)

    plt.figure(figsize=(9, 6))
    plt.barh(top_features[feature_col], top_features[importance_col])
    plt.xlabel("Feature importance score")
    plt.title("Day 17 - Top 10 Predictive Features")
    save_chart("top_feature_importance.png")

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------
    print("\n" + "=" * 60)
    print("DAY 17 VISUALIZATION COMPLETED")
    print("=" * 60)
    print(f"Charts saved in: {CHART_DIR}")
    print(f"Models compared: {len(comparison)}")
    print(f"Test predictions visualized: {len(predictions)}")
    print(f"Features ranked: {len(importance)}")


if __name__ == "__main__":
    main()
