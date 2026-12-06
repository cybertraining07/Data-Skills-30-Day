
import pandas as pd

data = {
    "Order_ID": [4001, 4002, 4003, 4003, 4004, 4005, 4005],
    "Customer": [
        "John Smith",
        "Mary Johnson",
        "Peter Brown",
        "Peter Brown",
        "Sarah White",
        "David Green",
        "David Green"
    ],
    "Product": [
        "Laptop",
        "Mouse",
        "Keyboard",
        "Keyboard",
        "Monitor",
        "Desk",
        "Desk"
    ],
    "Amount": [1200, 25, 80, 80, 450, 300, 350]
}

df = pd.DataFrame(data)

print("ORIGINAL DATA")
print(df.to_string(index=False))

# 1. Detect exact duplicate rows
exact_duplicates = df.duplicated()

print("\nEXACT DUPLICATE ROWS")
print(df[exact_duplicates].to_string(index=False))

# 2. Detect duplicate business identifiers
business_duplicates = df.duplicated(
    subset=["Order_ID"],
    keep=False
)

print("\nDUPLICATE ORDER IDS")
print(df[business_duplicates].to_string(index=False))

# 3. Separate unique orders from duplicate orders
unique_orders = df.drop_duplicates(
    subset=["Order_ID"],
    keep="first"
)

duplicate_orders = df[business_duplicates]

# 4. Save separate files
unique_orders.to_csv("day03_unique_orders.csv", index=False)
duplicate_orders.to_csv("day03_duplicate_orders_review.csv", index=False)

print("\nSUMMARY")
print("Original records:", len(df))
print("Exact duplicate rows:", exact_duplicates.sum())
print("Records with duplicate Order_ID:", business_duplicates.sum())
print("Unique Order_ID records:", len(unique_orders))

print("\nFiles saved successfully.")
