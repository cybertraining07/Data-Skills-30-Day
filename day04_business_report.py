
import pandas as pd

# ==========================================
# 1. LOAD DATA
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")
df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# 2. OVERALL BUSINESS PERFORMANCE
# ==========================================

total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()

# ==========================================
# 3. PRODUCT PERFORMANCE
# ==========================================

product_summary = df.groupby("Product").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

product_summary = product_summary.sort_values(
    by="Total_Revenue",
    ascending=False
)

# ==========================================
# 4. REGIONAL PERFORMANCE
# ==========================================

region_summary = df.groupby("Region").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

region_summary = region_summary.sort_values(
    by="Total_Revenue",
    ascending=False
)

# ==========================================
# 5. MONTHLY PERFORMANCE
# ==========================================

monthly_summary = df.groupby(
    df["Date"].dt.month
).agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

monthly_summary = monthly_summary.rename(
    columns={"Date": "Month_Number"}
)

# ==========================================
# 6. DISPLAY BUSINESS REPORT
# ==========================================

print("=" * 50)
print("       BUSINESS SALES PERFORMANCE REPORT")
print("=" * 50)

print("\nOVERALL BUSINESS METRICS")
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)
print("Total Revenue: $", total_revenue)
print("Average Order Revenue: $", round(average_revenue, 2))

print("\nPRODUCT PERFORMANCE")
print(product_summary.to_string(index=False))

print("\nREGIONAL PERFORMANCE")
print(region_summary.to_string(index=False))

print("\nMONTHLY PERFORMANCE")
print(monthly_summary.to_string(index=False))

# ==========================================
# 7. EXPORT BUSINESS REPORT
# ==========================================

product_summary.to_csv("day04_report_products.csv", index=False)
region_summary.to_csv("day04_report_regions.csv", index=False)
monthly_summary.to_csv("day04_report_monthly.csv", index=False)

print("\nBusiness report files saved successfully.")
