
import pandas as pd

# Create a sample sales dataset
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1004, 1005, 1006],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Monitor", "Laptop", None],
    "Quantity": [2, 5, None, 1, 1, 3, 4],
    "Price": [900, 25, 45, 200, 200, 900, 30],
    "Region": ["Canada", "USA", "Canada", "UK", "UK", "USA", "Canada"]
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv("sales_data.csv", index=False)

# Display dataset
print("\n--- SALES DATA ---")
print(df)

# Inspect dataset
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())
