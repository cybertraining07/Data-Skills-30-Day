from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
RECORDS = 3000

def generate_sales_data():
    rng = np.random.default_rng(SEED)

    start_date = pd.Timestamp("2025-01-01")
    end_date = pd.Timestamp("2026-12-31")
    days = (end_date - start_date).days

    dates = start_date + pd.to_timedelta(
        rng.integers(0, days + 1, RECORDS), unit="D"
    )

    regions = ["North", "South", "East", "West", "Central"]
    categories = ["Technology", "Furniture", "Office Supplies", "Accessories"]
    products = {
        "Technology": ["Laptop", "Monitor", "Keyboard", "Tablet", "Printer"],
        "Furniture": ["Office Chair", "Desk", "Bookshelf", "Filing Cabinet"],
        "Office Supplies": ["Paper", "Pens", "Notebooks", "Stapler", "Folders"],
        "Accessories": ["Headphones", "Mouse", "Webcam", "USB Hub", "Docking Station"],
    }
    segments = ["Consumer", "Corporate", "Small Business"]
    channels = ["Online", "Retail Store", "Wholesale"]
    payment_methods = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer"]

    category = rng.choice(categories, RECORDS, p=[0.30, 0.22, 0.28, 0.20])
    product = [rng.choice(products[c]) for c in category]
    region = rng.choice(regions, RECORDS)
    quantity = rng.integers(1, 11, RECORDS)
    unit_prices = {
        "Laptop": 950, "Monitor": 280, "Keyboard": 65, "Tablet": 420,
        "Printer": 210, "Office Chair": 240, "Desk": 390,
        "Bookshelf": 180, "Filing Cabinet": 160, "Paper": 12,
        "Pens": 8, "Notebooks": 15, "Stapler": 18, "Folders": 10,
        "Headphones": 95, "Mouse": 35, "Webcam": 75,
        "USB Hub": 30, "Docking Station": 140,
    }

    base_price = np.array([unit_prices[p] for p in product])
    discount = rng.choice(
        [0.00, 0.05, 0.10, 0.15, 0.20, 0.25],
        RECORDS,
        p=[0.25, 0.20, 0.25, 0.15, 0.10, 0.05],
    )
    sales = base_price * quantity * (1 - discount)
    cost_rate = rng.uniform(0.48, 0.78, RECORDS)
    profit = sales * (1 - cost_rate)

    # Add modest seasonal variation to the simulated revenue.
    seasonal_factor = 1 + 0.12 * np.sin(
        2 * np.pi * (pd.DatetimeIndex(dates).month - 1) / 12
    )
    sales = sales * seasonal_factor
    profit = profit * seasonal_factor

    df = pd.DataFrame({
        "Order_ID": [f"ORD-{i:05d}" for i in range(1, RECORDS + 1)],
        "Order_Date": dates,
        "Region": region,
        "Category": category,
        "Product": product,
        "Segment": rng.choice(segments, RECORDS),
        "Sales_Channel": rng.choice(channels, RECORDS, p=[0.55, 0.30, 0.15]),
        "Payment_Method": rng.choice(payment_methods, RECORDS),
        "Quantity": quantity,
        "Discount": discount,
        "Sales": np.round(sales, 2),
        "Cost": np.round(sales - profit, 2),
        "Profit": np.round(profit, 2),
    })

    df = df.sort_values("Order_Date").reset_index(drop=True)
    output = Path("data/daily_sales_transactions.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)

    print("Sales dataset generated successfully.")
    print(f"Records: {len(df):,}")
    print(f"Date range: {df['Order_Date'].min():%Y-%m-%d} to {df['Order_Date'].max():%Y-%m-%d}")
    print(f"Columns: {len(df.columns)}")
    print(f"Total sales: ${df['Sales'].sum():,.2f}")
    print(f"Total profit: ${df['Profit'].sum():,.2f}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Saved to: {output}")

if __name__ == "__main__":
    generate_sales_data()
