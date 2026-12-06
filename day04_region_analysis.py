
import pandas as pd

# Load the sales dataset
df = pd.read_csv("day04_sales_dataset.csv")

# Group sales by region
region_summary = df.groupby("Region").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Average_Revenue=("Revenue", "mean")
).reset_index()

# Sort regions by revenue
region_summary = region_summary.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Display results
print("REGIONAL SALES ANALYSIS")
print(region_summary.to_string(index=False))

# Export results
region_summary.to_csv(
    "day04_region_summary.csv",
    index=False
)

print("\nRegional summary saved successfully.")
