
import pandas as pd

df = pd.read_csv("raw_sales_data.csv")

original_count = len(df)

# 1. Remove exact duplicate records
df = df.drop_duplicates().copy()

# 2. Convert dates
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# 3. Identify records requiring review
missing_customer = df["Customer"].isna()
invalid_date = df["Order_Date"].isna()
invalid_quantity = df["Quantity"].isna() | (df["Quantity"] <= 0)

# 4. Identify sales mismatches where quantity is available
expected_sales = df["Quantity"] * df["Unit_Price"]

sales_mismatch = (
    df["Quantity"].notna()
    & (df["Quantity"] > 0)
    & (df["Sales_Amount"] != expected_sales)
)

# 5. Flag records that cannot be validated
missing_quantity = df["Quantity"].isna()

# Combine review conditions
needs_review = (
    missing_customer
    | invalid_date
    | invalid_quantity
    | sales_mismatch
    | missing_quantity
)

review_records = df[needs_review].copy()
clean_records = df[~needs_review].copy()

# Add review reasons
def review_reason(row):
    reasons = []

    if pd.isna(row["Customer"]):
        reasons.append("Missing customer")

    if pd.isna(row["Order_Date"]):
        reasons.append("Invalid date")

    if pd.isna(row["Quantity"]):
        reasons.append("Missing quantity")

    elif row["Quantity"] <= 0:
        reasons.append("Invalid quantity")

    elif row["Sales_Amount"] != row["Quantity"] * row["Unit_Price"]:
        reasons.append("Sales calculation mismatch")

    return "; ".join(reasons)

review_records["Review_Reason"] = review_records.apply(
    review_reason, axis=1
)

# Export results
clean_records.to_csv("day07_clean_records.csv", index=False)
review_records.to_csv("day07_review_records.csv", index=False)

print("DAY 7 CLEANING PIPELINE")
print("=" * 40)
print("Original records:", original_count)
print("After duplicate removal:", len(df))
print("Duplicate records removed:", original_count - len(df))
print("Clean records:", len(clean_records))
print("Review records:", len(review_records))
print("Missing customer records:", missing_customer.sum())
print("Invalid date records:", invalid_date.sum())
print("Invalid quantity records:", invalid_quantity.sum())
print("Missing quantity records:", missing_quantity.sum())
print("Sales mismatches:", sales_mismatch.sum())

print("\nCleaning pipeline completed successfully.")
