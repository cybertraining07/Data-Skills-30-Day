
import pandas as pd
import random
from pathlib import Path

random.seed(42)

NUMBER_OF_CUSTOMERS = 100
NUMBER_OF_TRANSACTIONS = 500

customers = [
    f"CUST{number:04d}"
    for number in range(1, NUMBER_OF_CUSTOMERS + 1)
]

products = [
    "Electronics",
    "Clothing",
    "Home & Kitchen",
    "Sports",
    "Books",
    "Beauty"
]

payment_methods = [
    "Credit Card",
    "Debit Card",
    "PayPal",
    "Cash"
]

transactions = []

start_date = pd.Timestamp("2025-01-01")
end_date = pd.Timestamp("2026-12-01")

date_range = (end_date - start_date).days

# Guarantee that all 100 customers appear at least once.
assigned_customers = customers.copy()

# Randomly assign the remaining transactions.
assigned_customers.extend(
    random.choices(
        customers,
        k=NUMBER_OF_TRANSACTIONS - NUMBER_OF_CUSTOMERS
    )
)

random.shuffle(assigned_customers)

for transaction_number, customer_id in enumerate(
    assigned_customers,
    start=1
):
    transaction_date = (
        start_date
        + pd.Timedelta(days=random.randint(0, date_range))
    )

    transactions.append({
        "Transaction_ID": f"TXN{transaction_number:05d}",
        "Customer_ID": customer_id,
        "Transaction_Date": transaction_date.strftime("%Y-%m-%d"),
        "Product_Category": random.choice(products),
        "Purchase_Amount": round(random.uniform(20, 1500), 2),
        "Payment_Method": random.choice(payment_methods),
        "Quantity": random.randint(1, 5)
    })

df = pd.DataFrame(transactions)

df = df.sort_values(
    by="Transaction_Date"
).reset_index(drop=True)

output_file = Path("customer_transactions.csv")
df.to_csv(output_file, index=False)

print("=" * 55)
print("DAY 10 CUSTOMER DATA GENERATION")
print("=" * 55)

print(f"Total transactions: {len(df)}")
print(f"Unique customers: {df['Customer_ID'].nunique()}")
print(f"Product categories: {df['Product_Category'].nunique()}")
print(f"Total revenue: ${df['Purchase_Amount'].sum():,.2f}")

print(
    f"Date range: {df['Transaction_Date'].min()} "
    f"to {df['Transaction_Date'].max()}"
)

print("\nFirst five transactions:")
print(df.head().to_string(index=False))

print(f"\nDataset saved: {output_file}")
print("Data generation completed successfully.")
