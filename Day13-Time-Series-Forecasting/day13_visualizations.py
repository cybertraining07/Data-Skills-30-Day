
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def plot_revenue_trend():
    df = pd.read_csv(
        OUTPUT_DIR / "time_series_analysis.csv",
        parse_dates=["date"],
        index_col="date",
    )

    plt.figure(figsize=(14, 6))
    plt.plot(df.index, df["revenue"], alpha=0.35, label="Daily Revenue")
    plt.plot(df.index, df["revenue_7day_avg"], label="7-Day Average")
    plt.plot(df.index, df["revenue_30day_avg"], label="30-Day Average")
    plt.plot(df.index, df["revenue_90day_avg"], label="90-Day Average")

    plt.title("Daily Sales Revenue and Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_trend.png", dpi=300)
    plt.close()


def plot_decomposition():
    df = pd.read_csv(
        OUTPUT_DIR / "decomposition.csv",
        index_col=0,
        parse_dates=True,
    )

    fig, axes = plt.subplots(4, 1, figsize=(14, 11), sharex=True)

    columns = [
        ("observed", "Observed Revenue"),
        ("trend", "Trend"),
        ("seasonal", "Weekly Seasonality"),
        ("residual", "Residual"),
    ]

    for ax, (column, title) in zip(axes, columns):
        ax.plot(df.index, df[column])
        ax.set_title(title)
        ax.set_ylabel("Revenue ($)")

    axes[-1].set_xlabel("Date")
    fig.suptitle("Time Series Decomposition", fontsize=16)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "time_series_decomposition.png", dpi=300)
    plt.close()


def plot_forecasts():
    df = pd.read_csv(
        OUTPUT_DIR / "sales_forecasts.csv",
        parse_dates=["date"],
        index_col="date",
    )

    plt.figure(figsize=(14, 6))
    plt.plot(df.index, df["actual"], label="Actual Revenue", linewidth=2)

    for column in [
        "Naive",
        "Moving Average",
        "Exponential Smoothing",
    ]:
        plt.plot(df.index, df[column], label=column, alpha=0.85)

    plt.title("Actual vs Forecasted Sales Revenue")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "actual_vs_forecast.png", dpi=300)
    plt.close()


def plot_model_comparison():
    df = pd.read_csv(
        OUTPUT_DIR / "forecast_model_comparison.csv"
    )

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    metrics = ["MAE", "RMSE", "MAPE"]

    for ax, metric in zip(axes, metrics):
        sns.barplot(
            data=df,
            x="Model",
            y=metric,
            ax=ax,
        )
        ax.set_title(f"Model Comparison: {metric}")
        ax.tick_params(axis="x", rotation=25)

    fig.suptitle("Forecasting Model Performance", fontsize=16)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "model_performance.png", dpi=300)
    plt.close()


def main():
    print("=" * 65)
    print("DAY 13: GENERATING VISUALIZATIONS")
    print("=" * 65)

    plot_revenue_trend()
    print("Created: revenue_trend.png")

    plot_decomposition()
    print("Created: time_series_decomposition.png")

    plot_forecasts()
    print("Created: actual_vs_forecast.png")

    plot_model_comparison()
    print("Created: model_performance.png")

    print("\nAll four visualizations generated successfully.")
    print("Output directory:", OUTPUT_DIR)
    print("=" * 65)


if __name__ == "__main__":
    main()
