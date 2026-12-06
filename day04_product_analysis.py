
import pandas as pd

# ==========================================
# 1. LOAD SALES DATASET
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")

# ==========================================
# 2. GROUP SALES BY PRODUCT
# ==========================================

product_summary = df.groupby("Product").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Average_Revenue=("Revenue", "mean")
).reset_index()

# ==========================================
# 3. SORT BY TOTAL REVENUE
# ==========================================

product_summary = product_summary.sort_values(
    by="Total_Revenue",
    ascending=False
)

# ==========================================
# 4. DISPLAY PRODUCT ANALYSIS
# ==========================================

print("PRODUCT SALES ANALYSIS")

print(product_summary.to_string(index=False))

# ==========================================
# 5. EXPORT PRODUCT SUMMARY
# ==========================================

product_summary.to_csv(
    "day04_product_summary.csv",
    index=False
)

print("\nProduct summary saved successfully.")


