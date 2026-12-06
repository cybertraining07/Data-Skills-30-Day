
import pandas as pd

# Load the sales dataset
df = pd.read_csv("day04_sales_dataset.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Extract month
df["Month"] = df["Date"].dt.strftime("%B")

# Group revenue by month
monthly_summary = df.groupby("Month").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

# Ensure chronological order
month_order = ["January", "February", "March"]

monthly_summary["Month"] = pd.Categorical(
    monthly_summary["Month"],
    categories=month_order,
    ordered=True
)

monthly_summary = monthly_summary.sort_values("Month")

# Display results
print("MONTHLY SALES ANALYSIS")
print(monthly_summary.to_string(index=False))

# Export results
monthly_summary.to_csv(
    "day04_monthly_summary.csv",
    index=False
)

print("\nMonthly summary saved successfully.")
