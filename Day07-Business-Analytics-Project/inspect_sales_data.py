
import pandas as pd

# Load raw business data
df = pd.read_csv("raw_sales_data.csv")

print("=" * 50)
print("BUSINESS DATA QUALITY INSPECTION")
print("=" * 50)

# Basic dataset information
print("\n1. DATASET OVERVIEW")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("Memory usage:", df.memory_usage(deep=True).sum(), "bytes")

# Column data types
print("\n2. DATA TYPES")
print(df.dtypes)

# Missing values
print("\n3. MISSING VALUES")
missing = df.isnull().sum()
print(missing)

# Duplicate records
print("\n4. DUPLICATE RECORDS")
print("Exact duplicate rows:", df.duplicated().sum())
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())

# Invalid dates
parsed_dates = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)
print("\n5. INVALID DATES")
print("Invalid date records:", parsed_dates.isna().sum())

# Invalid quantities
invalid_quantity = df["Quantity"].isna() | (df["Quantity"] <= 0)
print("\n6. INVALID QUANTITIES")
print("Invalid quantity records:", invalid_quantity.sum())

# Sales calculation mismatches
expected_sales = df["Quantity"] * df["Unit_Price"]
mismatches = (
    df["Sales_Amount"].notna()
    & df["Quantity"].notna()
    & (df["Sales_Amount"] != expected_sales)
)

print("\n7. SALES CALCULATION MISMATCHES")
print("Mismatched records:", mismatches.sum())

# Save inspection report
report = pd.DataFrame({
    "Quality_Check": [
        "Total Records",
        "Total Columns",
        "Missing Customer Names",
        "Missing Quantities",
        "Exact Duplicate Rows",
        "Invalid Dates",
        "Invalid Quantities",
        "Sales Calculation Mismatches"
    ],
    "Result": [
        len(df),
        len(df.columns),
        df["Customer"].isna().sum(),
        df["Quantity"].isna().sum(),
        df.duplicated().sum(),
        parsed_dates.isna().sum(),
        invalid_quantity.sum(),
        mismatches.sum()
    ]
})

report.to_csv("day07_quality_inspection.csv", index=False)

print("\nQuality report saved: day07_quality_inspection.csv")
