
import pandas as pd

# Load cleaned records
df = pd.read_csv(
    "day07_clean_records.csv",
    parse_dates=["Order_Date"]
)

# Business KPIs
total_revenue = df["Sales_Amount"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

print("=" * 50)
print("BUSINESS PERFORMANCE ANALYSIS")
print("=" * 50)

print("\n1. BUSINESS KPIs")
print("Total Revenue: ${:,.2f}".format(total_revenue))
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)
print("Average Order Value: ${:,.2f}".format(average_order_value))

# Product analysis
product_summary = (
    df.groupby("Product")
    .agg(
        Orders=("Order_ID", "nunique"),
        Units_Sold=("Quantity", "sum"),
        Revenue=("Sales_Amount", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

print("\n2. REVENUE BY PRODUCT")
print(product_summary)

# Regional analysis
region_summary = (
    df.groupby("Region")
    .agg(
        Orders=("Order_ID", "nunique"),
        Units_Sold=("Quantity", "sum"),
        Revenue=("Sales_Amount", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

print("\n3. REVENUE BY REGION")
print(region_summary)

# Monthly analysis
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_summary = (
    df.groupby("Month")
    .agg(
        Orders=("Order_ID", "nunique"),
        Revenue=("Sales_Amount", "sum")
    )
    .sort_index()
)

print("\n4. MONTHLY REVENUE")
print(monthly_summary)

# Export business summaries
product_summary.to_csv("day07_product_summary.csv")
region_summary.to_csv("day07_region_summary.csv")
monthly_summary.to_csv("day07_monthly_summary.csv")

print("\nBusiness analysis completed successfully.")
print("Three business summary files exported.")
