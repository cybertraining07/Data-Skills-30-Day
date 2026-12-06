
import pandas as pd

from day02_validation_functions import (
    validate_quantity,
    validate_price,
    validate_product,
)

# Sample customer dataset
df = pd.DataFrame({
    "Order_ID": [2001, 2002, 2003, 2004, 2005],
    "Product": ["Laptop", "", "Mouse", "Keyboard", "Monitor"],
    "Quantity": [2, 3, -1, "two", 1],
    "Price": [900, 25, 30, 45, -200],
    "Region": ["Canada", "USA", "Canada", "UK", "Canada"]
})

# Apply reusable validation functions
df["Product_Check"] = df["Product"].apply(validate_product)
df["Quantity_Check"] = df["Quantity"].apply(validate_quantity)
df["Price_Check"] = df["Price"].apply(validate_price)

# Classify each record
def classify_record(row):
    checks = [
        row["Product_Check"],
        row["Quantity_Check"],
        row["Price_Check"]
    ]

    if any(check.startswith("Invalid") for check in checks):
        return "Invalid"

    if any(check.startswith("Needs Review") for check in checks):
        return "Needs Review"

    return "Valid"


df["Final_Status"] = df.apply(classify_record, axis=1)

# Save results
df.to_csv("day02_integrated_results.csv", index=False)

print("===== INTEGRATED VALIDATION REPORT =====")
print(df.to_string(index=False))

print("\n===== SUMMARY =====")
print(df["Final_Status"].value_counts().to_string())

print("\nResults saved to day02_integrated_results.csv")
