
"""DAY 19 — MODEL OPTIMIZATION VISUALIZATIONS"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)


def save_bar_chart(df, column, title, ylabel, filename):
    df = df.sort_values(column, ascending=True)

    plt.figure(figsize=(11, 6))
    plt.barh(df["model"], df[column])
    plt.title(title)
    plt.xlabel(ylabel)
    plt.ylabel("Model")
    plt.grid(axis="x", alpha=0.25)
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=150)
    plt.close()


def main():
    comparison = pd.read_csv(
        OUTPUT_DIR / "all_model_comparison.csv"
    )

    save_bar_chart(
        comparison,
        "test_rmse",
        "Day19 — Test RMSE Model Comparison",
        "RMSE (lower is better)",
        "model_rmse_comparison.png",
    )

    save_bar_chart(
        comparison,
        "test_mae",
        "Day19 — Test MAE Model Comparison",
        "MAE (lower is better)",
        "model_mae_comparison.png",
    )

    save_bar_chart(
        comparison,
        "test_r2",
        "Day19 — Test R² Model Comparison",
        "R² (higher is better)",
        "model_r2_comparison.png",
    )

    rf_comparison = comparison[
        comparison["model"].isin([
            "Random Forest",
            "Optimized Random Forest",
        ])
    ].copy()

    save_bar_chart(
        rf_comparison,
        "test_rmse",
        "Day19 — Random Forest Before and After Optimization",
        "RMSE (lower is better)",
        "random_forest_optimization_comparison.png",
    )

    print("=" * 60)
    print("DAY 19 — VISUALIZATIONS")
    print("=" * 60)

    for chart in sorted(CHART_DIR.glob("*.png")):
        print(f"Created: {chart.name}")

    print("\nTotal charts:", len(list(CHART_DIR.glob("*.png"))))
    print("VISUALIZATION GENERATION COMPLETED")


if __name__ == "__main__":
    main()
