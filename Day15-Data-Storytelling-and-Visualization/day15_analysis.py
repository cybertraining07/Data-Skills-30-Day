
from pathlib import Path

import pandas as pd


DATA_FILE = Path("data/retail_business_performance.csv")


def load_sales_data(path=DATA_FILE):
    """Load and validate retail transaction data."""

    df = pd.read_csv(path, parse_dates=["Order_Date"])

    required_columns = [
        "Order_ID",
        "Order_Date",
        "Year",
        "Month",
        "Region",
        "Category",
        "Product",
        "Segment",
        "Sales_Channel",
        "Quantity",
        "Unit_Price",
        "Discount",
        "Sales",
        "Cost",
        "Profit",
    ]

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if df.empty:
        raise ValueError("The sales dataset is empty.")

    if df["Order_ID"].duplicated().any():
        raise ValueError("Duplicate order IDs detected.")

    if df.isna().any().any():
        raise ValueError("Missing values detected.")

    return df


def calculate_kpis(df):
    """Calculate executive business performance indicators."""

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()
    total_quantity = df["Quantity"].sum()

    average_order_value = (
        total_sales / total_orders if total_orders else 0
    )

    profit_margin = (
        total_profit / total_sales * 100 if total_sales else 0
    )

    average_discount = df["Discount"].mean() * 100

    return {
        "Total Revenue": round(total_sales, 2),
        "Total Profit": round(total_profit, 2),
        "Total Orders": int(total_orders),
        "Total Quantity": int(total_quantity),
        "Average Order Value": round(average_order_value, 2),
        "Profit Margin": round(profit_margin, 2),
        "Average Discount": round(average_discount, 2),
    }


def yearly_performance(df):
    """Summarize annual sales and profitability."""

    result = (
        df.groupby("Year")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"] * 100
    )

    return result


def monthly_performance(df):
    """Analyze monthly sales trends."""

    result = (
        df.groupby(
            pd.Grouper(key="Order_Date", freq="MS")
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"] * 100
    )

    return result


def regional_performance(df):
    """Compare business performance across regions."""

    result = (
        df.groupby("Region")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"] * 100
    )

    return result.sort_values("Sales", ascending=False)


def category_performance(df):
    """Compare sales and profitability by category."""

    result = (
        df.groupby("Category")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"] * 100
    )

    return result.sort_values("Sales", ascending=False)


def product_performance(df):
    """Rank products by revenue."""

    result = (
        df.groupby("Product")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )

    return result.sort_values("Sales", ascending=False)


def segment_performance(df):
    """Analyze customer segment contributions."""

    result = (
        df.groupby("Segment")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
    )

    result["Revenue_Share"] = (
        result["Sales"] / result["Sales"].sum() * 100
    )

    return result.sort_values("Sales", ascending=False)


def discount_performance(df):
    """Evaluate sales and profit across discount levels."""

    result = (
        df.groupby("Discount")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Average_Profit=("Profit", "mean"),
        )
        .reset_index()
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"] * 100
    )

    result["Discount_Percent"] = result["Discount"] * 100

    return result.sort_values("Discount")


def channel_performance(df):
    """Analyze sales channels."""

    result = (
        df.groupby("Sales_Channel")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
    )

    return result.sort_values("Sales", ascending=False)


def generate_business_insights(df):
    """Generate concise executive business findings."""

    if df.empty:
        return ["No business data is available for analysis."]

    kpis = calculate_kpis(df)

    regions = regional_performance(df)
    categories = category_performance(df)
    products = product_performance(df)
    segments = segment_performance(df)
    discounts = discount_performance(df)
    yearly = yearly_performance(df)

    insights = []

    insights.append(
        f"Total revenue reached ${kpis['Total Revenue']:,.2f}."
    )

    insights.append(
        f"Total profit reached ${kpis['Total Profit']:,.2f}."
    )

    insights.append(
        f"Overall profit margin was {kpis['Profit Margin']:.2f}%."
    )

    insights.append(
        f"The highest-revenue region was {regions.iloc[0]['Region']}."
    )

    insights.append(
        f"The leading product category was {categories.iloc[0]['Category']}."
    )

    insights.append(
        f"The highest-revenue product was {products.iloc[0]['Product']}."
    )

    insights.append(
        f"The largest customer segment by revenue was {segments.iloc[0]['Segment']}."
    )

    best_discount = discounts.loc[
        discounts["Profit_Margin"].idxmax()
    ]

    insights.append(
        f"The highest observed profit margin occurred at "
        f"{best_discount['Discount_Percent']:.0f}% discount."
    )

    if len(yearly) >= 2:
        previous = yearly.iloc[-2]["Sales"]
        latest = yearly.iloc[-1]["Sales"]

        growth = (
            (latest - previous) / previous * 100
            if previous else 0
        )

        insights.append(
            f"Revenue changed by {growth:.2f}% between "
            f"{int(yearly.iloc[-2]['Year'])} and "
            f"{int(yearly.iloc[-1]['Year'])}."
        )

    return insights


def run_analysis():
    """Run the complete business analysis."""

    df = load_sales_data()

    print("\nDAY 15 BUSINESS PERFORMANCE ANALYSIS")
    print("=" * 55)

    print("\nEXECUTIVE KPIs")

    for name, value in calculate_kpis(df).items():
        if name in ["Total Revenue", "Total Profit", "Average Order Value"]:
            print(f"{name}: ${value:,.2f}")
        else:
            print(f"{name}: {value:,.2f}")

    print("\nYEARLY PERFORMANCE")
    print(yearly_performance(df).round(2).to_string(index=False))

    print("\nREGIONAL PERFORMANCE")
    print(regional_performance(df).round(2).to_string(index=False))

    print("\nCATEGORY PERFORMANCE")
    print(category_performance(df).round(2).to_string(index=False))

    print("\nTOP FIVE PRODUCTS")
    print(product_performance(df).head(5).round(2).to_string(index=False))

    print("\nCUSTOMER SEGMENTS")
    print(segment_performance(df).round(2).to_string(index=False))

    print("\nDISCOUNT PERFORMANCE")
    print(discount_performance(df).round(2).to_string(index=False))

    print("\nBUSINESS STORYTELLING INSIGHTS")

    for number, insight in enumerate(
        generate_business_insights(df), start=1
    ):
        print(f"{number}. {insight}")


if __name__ == "__main__":
    run_analysis()
