
import pandas as pd

df = pd.read_csv("day08_sales_data.csv")

print("=" * 55)
print("DAY 8 GROUPBY AND AGGREGATION ANALYSIS")
print("=" * 55)

# 1. Revenue by product
product_analysis = df.groupby("Product").agg(
    Orders=("Order_ID", "count"),
    Units_Sold=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Average_Revenue=("Revenue", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n1. REVENUE BY PRODUCT")
print(product_analysis)

# 2. Revenue by region
region_analysis = df.groupby("Region").agg(
    Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Average_Revenue=("Revenue", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n2. REVENUE BY REGION")
print(region_analysis)

# 3. Performance by sales representative
rep_analysis = df.groupby("Sales_Rep").agg(
    Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Units_Sold=("Quantity", "sum")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n3. SALES REPRESENTATIVE PERFORMANCE")
print(rep_analysis)

# 4. Revenue by customer segment
segment_analysis = df.groupby("Customer_Segment").agg(
    Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Average_Revenue=("Revenue", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n4. CUSTOMER SEGMENT ANALYSIS")
print(segment_analysis)

# 5. Combined product and region analysis
product_region = df.groupby(
    ["Product", "Region"]
)["Revenue"].sum().unstack(fill_value=0).round(2)

print("\n5. PRODUCT REVENUE BY REGION")
print(product_region)
