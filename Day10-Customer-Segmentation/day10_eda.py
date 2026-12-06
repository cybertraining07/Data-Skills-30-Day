
import pandas as pd

# Load transaction data
df = pd.read_csv("customer_transactions.csv")

# Convert transaction date to datetime
df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"],
    errors="coerce"
)

print("=" * 60)
print("DAY 10 CUSTOMER TRANSACTION EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 1. Dataset dimensions
print("\n1. DATASET OVERVIEW")
print("-" * 60)
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print(f"Unique customers: {df['Customer_ID'].nunique()}")
print(f"Unique transactions: {df['Transaction_ID'].nunique()}")

# 2. Data types
print("\n2. DATA TYPES")
print("-" * 60)
print(df.dtypes)

# 3. Missing values
print("\n3. MISSING VALUES")
print("-" * 60)
missing = df.isnull().sum()
print(missing)

# 4. Duplicate records
print("\n4. DUPLICATE RECORDS")
print("-" * 60)
print(f"Exact duplicate rows: {df.duplicated().sum()}")
print(
    "Duplicate transaction IDs:",
    df["Transaction_ID"].duplicated().sum()
)

# 5. Numerical statistics
print("\n5. PURCHASE AMOUNT STATISTICS")
print("-" * 60)
print(df["Purchase_Amount"].describe().round(2))

# 6. Revenue by product category
print("\n6. REVENUE BY PRODUCT CATEGORY")
print("-" * 60)

category_revenue = (
    df.groupby("Product_Category")["Purchase_Amount"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

category_revenue.columns = [
    "Transactions",
    "Revenue",
    "Average_Purchase"
]

print(category_revenue.round(2))

# 7. Transactions by payment method
print("\n7. PAYMENT METHOD DISTRIBUTION")
print("-" * 60)
print(df["Payment_Method"].value_counts())

# 8. Monthly revenue
print("\n8. MONTHLY REVENUE")
print("-" * 60)

df["Month"] = df["Transaction_Date"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Month")["Purchase_Amount"]
    .sum()
)

print(monthly_revenue.tail(12).round(2))

# 9. Quantity analysis
print("\n9. QUANTITY ANALYSIS")
print("-" * 60)
print(df["Quantity"].describe().round(2))

# 10. Final summary
print("\n10. DATA QUALITY SUMMARY")
print("-" * 60)

print(f"Missing values: {df.isnull().sum().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}")
print(f"Invalid dates: {df['Transaction_Date'].isna().sum()}")
print(
    "Invalid purchase amounts:",
    (df["Purchase_Amount"] <= 0).sum()
)

print("\nExploratory data analysis completed successfully.")
