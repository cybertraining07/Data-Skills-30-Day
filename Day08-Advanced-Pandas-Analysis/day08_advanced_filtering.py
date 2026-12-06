
import pandas as pd

df = pd.read_csv("day08_sales_data.csv")

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("=" * 55)
print("DAY 8 ADVANCED SALES FILTERING")
print("=" * 55)

# 1. Laptop sales only
laptops = df[df["Product"] == "Laptop"]

print("\n1. LAPTOP SALES")
print(laptops[["Order_ID", "Region", "Quantity", "Revenue"]])
print("Laptop orders:", len(laptops))

# 2. Sales above $2,000
high_sales = df[df["Revenue"] > 2000]

print("\n2. SALES ABOVE $2,000")
print("Number of orders:", len(high_sales))
print("Total revenue:", round(high_sales["Revenue"].sum(), 2))

# 3. Canada sales with revenue above $1,000
canada_high_sales = df[
    (df["Region"] == "Canada") &
    (df["Revenue"] > 1000)
]

print("\n3. CANADA SALES ABOVE $1,000")
print(canada_high_sales[
    ["Order_ID", "Product", "Revenue"]
])

# 4. Corporate customers with discounts of at least 10%
corporate_discount = df[
    (df["Customer_Segment"] == "Corporate") &
    (df["Discount"] >= 0.10)
]

print("\n4. CORPORATE DISCOUNT ANALYSIS")
print("Matching orders:", len(corporate_discount))
print("Total revenue:", round(corporate_discount["Revenue"].sum(), 2))

# 5. Top 10 revenue transactions
top_10 = df.nlargest(10, "Revenue")

print("\n5. TOP 10 REVENUE TRANSACTIONS")
print(top_10[["Order_ID", "Product", "Region", "Revenue"]])
