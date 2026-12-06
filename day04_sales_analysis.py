
import pandas as pd

# ==========================================
# 1. CREATE SAMPLE SALES DATASET
# ==========================================

data = {
    "Order_ID": [
        7001, 7002, 7003, 7004, 7005,
        7006, 7007, 7008, 7009, 7010,
        7011, 7012
    ],
    "Date": [
        "2026-01-05", "2026-01-08", "2026-01-12",
        "2026-01-15", "2026-01-20", "2026-02-02",
        "2026-02-05", "2026-02-10", "2026-02-14",
        "2026-02-18", "2026-03-03", "2026-03-10"
    ],
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Laptop",
        "Monitor", "Mouse", "Laptop", "Keyboard",
        "Monitor", "Mouse", "Laptop", "Monitor"
    ],
    "Region": [
        "Canada", "USA", "Canada", "UK",
        "USA", "Canada", "UK", "USA",
        "Canada", "UK", "USA", "Canada"
    ],
    "Quantity": [2, 5, 3, 1, 2, 10, 1, 4, 2, 8, 3, 1],
    "Unit_Price": [
        900, 25, 80, 950, 450, 25,
        920, 85, 470, 25, 940, 460
    ]
}

df = pd.DataFrame(data)

# ==========================================
# 2. CALCULATE REVENUE
# ==========================================

df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# ==========================================
# 3. CONVERT DATE COLUMN
# ==========================================

df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# 4. INSPECT DATASET
# ==========================================

print("SALES DATASET")
print(df.to_string(index=False))

print("\nDATASET INFORMATION")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

print("\nCOLUMN DATA TYPES")
print(df.dtypes)

# ==========================================
# 5. BASIC BUSINESS METRICS
# ==========================================

print("\nBASIC SALES METRICS")

print("Total orders:", df["Order_ID"].nunique())
print("Total units sold:", df["Quantity"].sum())
print("Total revenue:", df["Revenue"].sum())
print("Average order revenue:", df["Revenue"].mean())
print("Highest order revenue:", df["Revenue"].max())
print("Lowest order revenue:", df["Revenue"].min())

# ==========================================
# 6. EXPORT DATASET
# ==========================================

df.to_csv("day04_sales_dataset.csv", index=False)

print("\nSales dataset saved successfully.")
