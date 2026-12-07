
"""
Day 11: Customer Cohort Analysis
Business visualizations and retention heatmaps.
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

sns.set_theme(style="whitegrid")


def load_analysis_data():
    """Load previously generated analysis files."""

    retention = pd.read_csv(
        OUTPUT_DIR / "retention_matrix.csv",
        index_col=0,
    )

    cohort_table = pd.read_csv(
        OUTPUT_DIR / "cohort_table.csv",
        index_col=0,
    )

    transactions = pd.read_csv(
        DATA_DIR / "transactions.csv",
        parse_dates=["order_date"],
    )

    retention.index = pd.to_datetime(retention.index)
    cohort_table.index = pd.to_datetime(cohort_table.index)

    retention.columns = retention.columns.astype(int)
    cohort_table.columns = cohort_table.columns.astype(int)

    return retention, cohort_table, transactions


def create_retention_heatmap(retention):
    """Visualize customer retention percentages."""

    plt.figure(figsize=(13, 8))

    sns.heatmap(
        retention,
        annot=True,
        fmt=".1f",
        cmap="YlGnBu",
        linewidths=0.5,
        vmin=0,
        vmax=100,
        cbar_kws={"label": "Retention (%)"},
    )

    plt.title(
        "Customer Cohort Retention Analysis",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )

    plt.xlabel("Months Since First Purchase")
    plt.ylabel("Customer Acquisition Cohort")

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "retention_heatmap.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def create_retention_trends(retention):
    """Plot retention trends for each cohort."""

    plt.figure(figsize=(13, 7))

    for cohort in retention.index:
        series = retention.loc[cohort].dropna()

        plt.plot(
            series.index,
            series.values,
            marker="o",
            linewidth=2,
            label=cohort.strftime("%b %Y"),
        )

    plt.title(
        "Monthly Customer Retention Trends",
        fontsize=16,
        fontweight="bold",
    )

    plt.xlabel("Months Since First Purchase")
    plt.ylabel("Retention (%)")

    plt.ylim(0, 105)
    plt.legend(
        title="Acquisition Cohort",
        bbox_to_anchor=(1.02, 1),
        loc="upper left",
    )

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "retention_trends.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def create_cohort_size_chart(cohort_table):
    """Compare original cohort sizes."""

    cohort_sizes = cohort_table.iloc[:, 0]

    plt.figure(figsize=(12, 6))

    sns.barplot(
        x=cohort_sizes.index.strftime("%b %Y"),
        y=cohort_sizes.values,
    )

    plt.title(
        "Monthly Customer Acquisition by Cohort",
        fontsize=15,
        fontweight="bold",
    )

    plt.xlabel("Acquisition Month")
    plt.ylabel("Number of Customers")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "cohort_sizes.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def create_revenue_chart(transactions):
    """Visualize revenue by product category."""

    revenue = (
        transactions.groupby("product_category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(11, 6))

    sns.barplot(
        x=revenue.values,
        y=revenue.index,
    )

    plt.title(
        "Revenue by Product Category",
        fontsize=15,
        fontweight="bold",
    )

    plt.xlabel("Total Revenue ($)")
    plt.ylabel("Product Category")

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "revenue_by_category.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def main():
    """Generate all visualizations."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("DAY 11: CUSTOMER COHORT VISUALIZATIONS")
    print("=" * 60)

    retention, cohort_table, transactions = load_analysis_data()

    create_retention_heatmap(retention)
    print("Created: retention_heatmap.png")

    create_retention_trends(retention)
    print("Created: retention_trends.png")

    create_cohort_size_chart(cohort_table)
    print("Created: cohort_sizes.png")

    create_revenue_chart(transactions)
    print("Created: revenue_by_category.png")

    print("\nAll four visualizations saved successfully.")


if __name__ == "__main__":
    main()
