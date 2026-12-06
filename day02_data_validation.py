
import pandas as pd

# Create a dataset containing intentional data-quality problems
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009],
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Monitor", "Desk",
        "", "Chair", "Lamp", "Table"
    ],
    "Quantity": [2, 5, -1, 1, 0, 3, "two", 4, 2],
    "Price": [900, 25, 45, -200, 150, 30, 80, 0, 120],
    "Region": [
        "Canada", "USA", "Canada", "UK", "Canada",
        "Canada", "USA", "UK", None
    ]
}

df = pd.DataFrame(data)

# Convert quantity to numeric for validation
quantity_numeric = pd.to_numeric(df["Quantity"], errors="coerce")

# Define validation rules
missing_product = df["Product"].isna() | (
    df["Product"].astype(str).str.strip() == ""
)

missing_region = df["Region"].isna() | (
    df["Region"].astype(str).str.strip() == ""
)

missing_quantity = df["Quantity"].isna()

invalid_quantity_format = (
    quantity_numeric.isna() & ~missing_quantity
)

invalid_quantity_value = (
    quantity_numeric.notna() & (quantity_numeric <= 0)
)

invalid_price = df["Price"].isna() | (df["Price"] <= 0)

# Store validation results
df["Validation_Status"] = "Valid"
df["Validation_Issues"] = ""

for index in df.index:
    issues = []

    if missing_product.iloc[index]:
        issues.append("Missing product")

    if missing_region.iloc[index]:
        issues.append("Missing region")

    if missing_quantity.iloc[index]:
        issues.append("Missing quantity")

    if invalid_quantity_format.iloc[index]:
        issues.append("Quantity is not numeric")

    if invalid_quantity_value.iloc[index]:
        issues.append("Quantity must be greater than zero")

    if invalid_price.iloc[index]:
        issues.append("Price must be greater than zero")

    if issues:
        df.at[index, "Validation_Issues"] = "; ".join(issues)

        if (
            invalid_quantity_format.iloc[index]
            or invalid_quantity_value.iloc[index]
            or invalid_price.iloc[index]
            or missing_quantity.iloc[index]
        ):
            df.at[index, "Validation_Status"] = "Invalid"
        else:
            df.at[index, "Validation_Status"] = "Needs Review"

# Separate records by status
valid = df[df["Validation_Status"] == "Valid"]
invalid = df[df["Validation_Status"] == "Invalid"]
review = df[df["Validation_Status"] == "Needs Review"]

# Save results
df.to_csv("day02_all_validated.csv", index=False)
valid.to_csv("day02_valid_sales.csv", index=False)
invalid.to_csv("day02_invalid_sales.csv", index=False)
review.to_csv("day02_review_sales.csv", index=False)

# Generate summary
print("\n===== DATA VALIDATION REPORT =====")
print("Total records:", len(df))
print("Valid records:", len(valid))
print("Invalid records:", len(invalid))
print("Records requiring review:", len(review))

print("\n===== VALIDATION DETAILS =====")
print(df[[
    "Order_ID",
    "Product",
    "Quantity",
    "Price",
    "Validation_Status",
    "Validation_Issues"
]].to_string(index=False))

print("\nValidation files saved successfully.")
