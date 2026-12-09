
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "business_performance_day16.csv"
CHART_DIR = BASE_DIR / "charts"

sns.set_theme(style="whitegrid", context="notebook")


def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Dataset not found. Run day16_generate_data.py first."
        )

    return pd.read_csv(DATA_FILE, parse_dates=["order_date"])


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        CHART_DIR / filename,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


def revenue_profit_trend(df):
    monthly = (
        df.set_index("order_date")
        .resample("MS")
        .agg(
            revenue=("net_revenue", "sum"),
            profit=("profit", "sum"),
        )
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        monthly["order_date"],
        monthly["revenue"],
        label="Net Revenue",
        linewidth=2,
    )
    ax.plot(
        monthly["order_date"],
        monthly["profit"],
        label="Profit",
        linewidth=2,
    )

    ax.set_title("Monthly Revenue and Profit Trends")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount ($)")
    ax.legend()

    save_chart("monthly_revenue_profit_trend.png")


def profit_by_segment(df):
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.barplot(
        data=df,
        x="customer_segment",
        y="profit",
        estimator="mean",
        errorbar=("ci", 95),
        ax=ax,
    )

    ax.set_title("Average Profit by Customer Segment")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Average Profit ($)")

    save_chart("average_profit_by_segment.png")


def delivery_satisfaction_relationship(df):
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.regplot(
        data=df,
        x="delivery_days",
        y="satisfaction_score",
        x_jitter=0.12,
        scatter_kws={"alpha": 0.25, "s": 18},
        line_kws={"linewidth": 2},
        ax=ax,
    )

    ax.set_title("Delivery Time vs Customer Satisfaction")
    ax.set_xlabel("Delivery Days")
    ax.set_ylabel("Satisfaction Score")

    save_chart("delivery_vs_satisfaction.png")


def correlation_heatmap(df):
    columns = [
        "gross_revenue",
        "net_revenue",
        "profit",
        "units",
        "discount_pct",
        "marketing_spend",
        "delivery_days",
        "satisfaction_score",
    ]

    correlation = df[columns].corr(method="pearson")

    fig, ax = plt.subplots(figsize=(11, 8))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        square=True,
        ax=ax,
    )

    ax.set_title("Business Metrics Correlation Heatmap")

    save_chart("correlation_heatmap.png")


def profit_distribution(df):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    sns.histplot(
        data=df,
        x="profit",
        bins=50,
        kde=True,
        ax=axes[0],
    )
    axes[0].set_title("Distribution of Order Profit")
    axes[0].set_xlabel("Profit ($)")

    sns.boxplot(
        data=df,
        y="profit",
        ax=axes[1],
    )
    axes[1].set_title("Profit Outlier Detection")
    axes[1].set_ylabel("Profit ($)")

    save_chart("profit_distribution_outliers.png")


def return_rate_by_region(df):
    regional = (
        df.groupby("region")["is_returned"]
        .mean()
        .mul(100)
        .reset_index(name="return_rate")
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    sns.barplot(
        data=regional,
        x="region",
        y="return_rate",
        ax=ax,
    )

    ax.set_title("Order Return Rate by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Return Rate (%)")

    save_chart("return_rate_by_region.png")


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()

    revenue_profit_trend(df)
    profit_by_segment(df)
    delivery_satisfaction_relationship(df)
    correlation_heatmap(df)
    profit_distribution(df)
    return_rate_by_region(df)

    print("=" * 55)
    print("DAY 16 — VISUALIZATION GENERATION")
    print("=" * 55)
    print("Charts generated: 6")
    print(f"Chart directory: {CHART_DIR}")

    for chart in sorted(CHART_DIR.glob("*.png")):
        print(f"Created: {chart.name}")

    print("=" * 55)


if __name__ == "__main__":
    main()
