
import pandas as pd

df = pd.read_csv("day08_sales_data.csv")

print("=" * 55)
print("DAY 8 ADVANCED PIVOT TABLE ANALYSIS")
print("=" * 55)

# 1. Revenue by product and region
pivot1 = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="Region",
    aggfunc="sum",
    fill_value=0
)

print("\n1. REVENUE BY PRODUCT AND REGION")
print(pivot1.round(2))

# 2. Orders by customer segment and region
pivot2 = pd.pivot_table(
    df,
    values="Order_ID",
    index="Customer_Segment",
    columns="Region",
    aggfunc="count",
    fill_value=0
)

print("\n2. ORDER COUNT BY SEGMENT AND REGION")
print(pivot2)

# 3. Revenue and quantity by product
pivot3 = pd.pivot_table(
    df,
    values=["Revenue", "Quantity"],
    index="Product",
    aggfunc={
        "Revenue": ["sum", "mean"],
        "Quantity": "sum"
    },
    fill_value=0
)

print("\n3. MULTIPLE METRICS BY PRODUCT")
print(pivot3.round(2))

# 4. Sales representative revenue by customer segment
pivot4 = pd.pivot_table(
    df,
    values="Revenue",
    index="Sales_Rep",
    columns="Customer_Segment",
    aggfunc="sum",
    fill_value=0,
    margins=True
)

print("\n4. SALES REPRESENTATIVE PERFORMANCE")
print(pivot4.round(2))
