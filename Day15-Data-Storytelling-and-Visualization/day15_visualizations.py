
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


DATA_FILE = Path("data/retail_business_performance.csv")
CHART_DIR = Path("charts")

CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook")


def load_data():
    """Load the retail dataset."""

    df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])

    if df.empty:
        raise ValueError("Dataset is empty.")

    return df


def save_chart(filename):
    """Save the current Matplotlib figure."""

    output_path = CHART_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def create_yearly_revenue_chart(df):
    """Visualize yearly revenue."""

    yearly = (
        df.groupby("Year")["Sales"]
        .sum()
        .reset_index()
    )

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=yearly,
        x="Year",
        y="Sales"
    )

    plt.title(
        "Annual Revenue Performance (2024–2026)",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Year")
    plt.ylabel("Revenue ($)")
    plt.ticklabel_format(style="plain", axis="y")

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="$%.0f",
            padding=4
        )

    save_chart("yearly_revenue.png")


def create_monthly_trend_chart(df):
    """Visualize monthly revenue and profit trends."""

    monthly = (
        df.groupby(
            pd.Grouper(key="Order_Date", freq="MS")
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    plt.figure(figsize=(14, 6))

    sns.lineplot(
        data=monthly,
        x="Order_Date",
        y="Sales",
        marker="o",
        label="Revenue"
    )

    sns.lineplot(
        data=monthly,
        x="Order_Date",
        y="Profit",
        marker="o",
        label="Profit"
    )

    plt.title(
        "Monthly Revenue and Profit Trends",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.legend()

    save_chart("monthly_revenue_profit.png")


def create_regional_chart(df):
    """Compare regional revenue."""

    regional = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=regional,
        x="Sales",
        y="Region"
    )

    plt.title(
        "Revenue Performance by Region",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Revenue ($)")
    plt.ylabel("Region")

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="$%.0f",
            padding=4
        )

    save_chart("regional_revenue.png")


def create_category_chart(df):
    """Show revenue contribution by category."""

    category = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    plt.figure(figsize=(10, 7))

    plt.pie(
        category["Sales"],
        labels=category["Category"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(
        "Revenue Contribution by Product Category",
        fontsize=15,
        fontweight="bold"
    )

    save_chart("category_revenue_share.png")


def create_segment_chart(df):
    """Compare customer segment revenue."""

    segments = (
        df.groupby("Segment")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=segments,
        x="Segment",
        y="Sales"
    )

    plt.title(
        "Revenue by Customer Segment",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Customer Segment")
    plt.ylabel("Revenue ($)")

    save_chart("customer_segment_revenue.png")


def create_discount_chart(df):
    """Analyze discount levels and profit margins."""

    discount = (
        df.groupby("Discount")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    discount["Profit_Margin"] = (
        discount["Profit"] / discount["Sales"] * 100
    )

    discount["Discount_Percent"] = (
        discount["Discount"] * 100
    )

    plt.figure(figsize=(10, 6))

    sns.lineplot(
        data=discount,
        x="Discount_Percent",
        y="Profit_Margin",
        marker="o",
        linewidth=2
    )

    plt.title(
        "Profit Margin Across Discount Levels",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Discount (%)")
    plt.ylabel("Profit Margin (%)")

    save_chart("discount_profit_margin.png")


def create_interactive_chart(df):
    """Create an interactive revenue chart."""

    monthly = (
        df.groupby(
            pd.Grouper(key="Order_Date", freq="MS")
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    fig = px.line(
        monthly,
        x="Order_Date",
        y=["Sales", "Profit"],
        title="Interactive Monthly Revenue and Profit",
        labels={
            "Order_Date": "Month",
            "value": "Amount ($)",
            "variable": "Metric"
        },
        markers=True
    )

    fig.update_layout(
        template="plotly_white",
        hovermode="x unified",
        legend_title="Business Metric"
    )

    output_path = CHART_DIR / "interactive_revenue_trend.html"

    fig.write_html(output_path)

    print(f"Saved: {output_path}")


def main():
    """Generate all business storytelling charts."""

    df = load_data()

    print("\nDAY 15 VISUALIZATION GENERATION")
    print("=" * 50)

    create_yearly_revenue_chart(df)
    create_monthly_trend_chart(df)
    create_regional_chart(df)
    create_category_chart(df)
    create_segment_chart(df)
    create_discount_chart(df)
    create_interactive_chart(df)

    print("\nVISUALIZATION GENERATION COMPLETE")
    print(f"Charts directory: {CHART_DIR.resolve()}")


if __name__ == "__main__":
    main()
