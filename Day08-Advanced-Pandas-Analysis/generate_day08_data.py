
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = {
    "Laptop": 1200,
    "Monitor": 450,
    "Keyboard": 80,
    "Mouse": 35,
    "Tablet": 600,
    "Headphones": 150
}

regions = ["Canada", "USA", "UK", "Australia"]
sales_reps = ["Alice", "Brian", "Charles", "Diana", "Edward"]
segments = ["Consumer", "Corporate", "Small Business"]

records = []
start_date = datetime(2026, 1, 1)

for order_id in range(9001, 9101):
    product = random.choice(list(products.keys()))
    quantity = random.randint(1, 10)
    unit_price = products[product]
    discount = random.choice([0, 0.05, 0.10, 0.15, 0.20])
    revenue = quantity * unit_price * (1 - discount)

    order_date = start_date + timedelta(days=random.randint(0, 89))

    records.append({
        "Order_ID": order_id,
        "Order_Date": order_date,
        "Product": product,
        "Region": random.choice(regions),
        "Sales_Rep": random.choice(sales_reps),
        "Customer_Segment": random.choice(segments),
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Discount": discount,
        "Revenue": round(revenue, 2)
    })

df = pd.DataFrame(records)

df.to_csv("day08_sales_data.csv", index=False)

print("=" * 50)
print("DAY 8 SALES DATASET CREATED")
print("=" * 50)
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Total revenue: $", round(df["Revenue"].sum(), 2))
print("\nFirst 5 records:")
print(df.head())
