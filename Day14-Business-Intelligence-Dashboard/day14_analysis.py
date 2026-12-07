
from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/daily_sales_transactions.csv")


def load_sales_data(path=DATA_PATH):
    """Load and validate the sales transaction dataset."""
    df = pd.read_csv(path, parse_dates=["Order_Date"])

    required_columns = [
        "Order_ID", "Order_Date", "Region", "Category",
        "Product", "Segment", "Sales_Channel", "Payment_Method",
        "Quantity", "Discount", "Sales", "Cost", "Profit",
    ]

    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    if df.empty:
        raise ValueError("Sales dataset is empty.")

    if df["Order_ID"].duplicated().any():
        raise ValueError("Duplicate order IDs detected.")

    if df[required_columns].isna().any().any():
        raise ValueError("Missing values detected in required columns.")

    return df


def calculate_kpis(df):
    """Calculate headline business performance indicators."""
    if df.empty:
        return {
            "total_sales": 0.0,
            "total_profit": 0.0,
            "total_orders": 0,
            "total_quantity": 0,
            "average_order_value": 0.0,
            "profit_margin": 0.0,
        }

    total_sales = float(df["Sales"].sum())
    total_profit = float(df["Profit"].sum())
    total_orders = int(df["Order_ID"].nunique())

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_quantity": int(df["Quantity"].sum()),
        "average_order_value": total_sales / total_orders if total_orders else 0.0,
        "profit_margin": total_profit / total_sales * 100 if total_sales else 0.0,
    }


def monthly_performance(df):
    result = df.copy()
    result["Month"] = result["Order_Date"].dt.to_period("M").astype(str)

    return (
        result.groupby("Month", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Month")
        .reset_index(drop=True)
    )


def regional_performance(df):
    return (
        df.groupby("Region", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index(drop=True)
    )


def category_performance(df):
    result = (
        df.groupby("Category", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index(drop=True)
    )

    result["Profit_Margin"] = (
        result["Profit"] / result["Sales"].replace(0, pd.NA) * 100
    ).fillna(0)

    return result


def product_performance(df):
    return (
        df.groupby(["Category", "Product"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index(drop=True)
    )


def segment_performance(df):
    return (
        df.groupby("Segment", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index(drop=True)
    )


def channel_performance(df):
    return (
        df.groupby("Sales_Channel", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index(drop=True)
    )


def daily_performance(df):
    return (
        df.groupby("Order_Date", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .sort_values("Order_Date")
        .reset_index(drop=True)
    )


def generate_business_insights(df):
    if df.empty:
        return ["No transactions match the selected filters."]

    kpis = calculate_kpis(df)
    region = regional_performance(df)
    category = category_performance(df)
    product = product_performance(df)

    insights = [
        f"Total revenue is ${kpis['total_sales']:,.2f}.",
        f"Total profit is ${kpis['total_profit']:,.2f}.",
        f"Overall profit margin is {kpis['profit_margin']:.2f}%.",
    ]

    if not region.empty:
        insights.append(
            f"Top region by sales: {region.iloc[0]['Region']} "
            f"(${region.iloc[0]['Sales']:,.2f})."
        )

    if not category.empty:
        insights.append(
            f"Top category by sales: {category.iloc[0]['Category']}."
        )

    if not product.empty:
        insights.append(
            f"Top product by sales: {product.iloc[0]['Product']}."
        )

    return insights


if __name__ == "__main__":
    sales_df = load_sales_data()
    kpis = calculate_kpis(sales_df)

    print("DAY 14 BUSINESS ANALYSIS")
    print("=" * 45)

    for key, value in kpis.items():
        print(f"{key.replace('_', ' ').title()}: {value:,.2f}")

    print("\nREGIONAL PERFORMANCE")
    print(regional_performance(sales_df).to_string(index=False))

    print("\nCATEGORY PERFORMANCE")
    print(category_performance(sales_df).to_string(index=False))

    print("\nBUSINESS INSIGHTS")
    for insight in generate_business_insights(sales_df):
        print(f"- {insight}")
