
from pathlib import Path
import numpy as np
import pandas as pd


OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "retail_business_performance.csv"

RANDOM_SEED = 42
RECORDS = 5000


def generate_sales_data():
    """Generate a reproducible retail business dataset."""

    rng = np.random.default_rng(RANDOM_SEED)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    dates = pd.date_range(
        start="2024-01-01",
        end="2026-12-31",
        freq="D"
    )

    regions = ["North", "South", "East", "West", "Central"]

    categories = [
        "Technology",
        "Furniture",
        "Office Supplies",
        "Accessories"
    ]

    products = {
        "Technology": ["Laptop", "Monitor", "Tablet", "Webcam"],
        "Furniture": ["Office Chair", "Desk", "Bookshelf", "Filing Cabinet"],
        "Office Supplies": ["Paper", "Pens", "Notebooks", "Folders"],
        "Accessories": ["Keyboard", "Mouse", "Headphones", "USB Hub"]
    }

    segments = ["Consumer", "Corporate", "Small Business"]

    channels = ["Online", "Retail Store", "Wholesale"]

    region_weights = [0.22, 0.24, 0.18, 0.20, 0.16]
    category_weights = [0.35, 0.25, 0.20, 0.20]
    segment_weights = [0.48, 0.32, 0.20]
    channel_weights = [0.45, 0.35, 0.20]

    records = []

    for order_number in range(1, RECORDS + 1):

        order_date = pd.Timestamp(rng.choice(dates))

        region = rng.choice(regions, p=region_weights)

        category = rng.choice(
            categories,
            p=category_weights
        )

        product = rng.choice(products[category])

        segment = rng.choice(
            segments,
            p=segment_weights
        )

        channel = rng.choice(
            channels,
            p=channel_weights
        )

        quantity = int(rng.integers(1, 11))

        base_prices = {
            "Technology": 650,
            "Furniture": 280,
            "Office Supplies": 35,
            "Accessories": 85
        }

        unit_price = (
            base_prices[category]
            * rng.uniform(0.75, 1.30)
        )

        discount = float(
            rng.choice(
                [0.00, 0.05, 0.10, 0.15, 0.20, 0.25],
                p=[0.15, 0.20, 0.25, 0.20, 0.15, 0.05]
            )
        )

        sales = quantity * unit_price * (1 - discount)

        cost = sales * rng.uniform(0.48, 0.75)

        profit = sales - cost

        records.append({
            "Order_ID": f"ORD-{order_number:05d}",
            "Order_Date": order_date,
            "Year": order_date.year,
            "Month": order_date.month,
            "Region": region,
            "Category": category,
            "Product": product,
            "Segment": segment,
            "Sales_Channel": channel,
            "Quantity": quantity,
            "Unit_Price": round(unit_price, 2),
            "Discount": discount,
            "Sales": round(sales, 2),
            "Cost": round(cost, 2),
            "Profit": round(profit, 2)
        })

    df = pd.DataFrame(records)

    df = df.sort_values("Order_Date").reset_index(drop=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nDAY 15 DATASET GENERATED")
    print("=" * 45)

    print(f"Records: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    print(
        f"Date range: {df['Order_Date'].min().date()} "
        f"to {df['Order_Date'].max().date()}"
    )

    print(f"Total Revenue: ${df['Sales'].sum():,.2f}")
    print(f"Total Profit: ${df['Profit'].sum():,.2f}")

    print(f"Missing Values: {df.isna().sum().sum()}")

    print(f"\nDataset saved to: {OUTPUT_FILE}")

    print("\nCATEGORY DISTRIBUTION")
    print(df["Category"].value_counts())

    return df


if __name__ == "__main__":
    generate_sales_data()
