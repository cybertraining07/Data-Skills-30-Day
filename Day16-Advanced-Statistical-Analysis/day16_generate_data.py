
from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
N_ROWS = 5000

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "business_performance_day16.csv"


def generate_dataset(n_rows: int = N_ROWS) -> pd.DataFrame:
    """Generate reproducible simulated retail business data."""
    rng = np.random.default_rng(SEED)

    dates = pd.date_range("2024-01-01", "2026-12-31", freq="D")

    regions = ["North", "South", "East", "West"]
    segments = ["Consumer", "Corporate", "Small Business"]
    categories = ["Technology", "Furniture", "Office Supplies", "Clothing"]

    products = {
        "Technology": ["Laptop", "Monitor", "Keyboard", "Tablet"],
        "Furniture": ["Desk", "Office Chair", "Bookshelf", "Cabinet"],
        "Office Supplies": ["Printer Paper", "Pens", "Folders", "Notebooks"],
        "Clothing": ["Jacket", "Shirt", "Shoes", "Uniform"],
    }

    category_prices = {
        "Technology": 420,
        "Furniture": 310,
        "Office Supplies": 35,
        "Clothing": 85,
    }

    category_cost_rates = {
        "Technology": 0.68,
        "Furniture": 0.62,
        "Office Supplies": 0.48,
        "Clothing": 0.55,
    }

    region_factors = {
        "North": 1.08,
        "South": 0.94,
        "East": 1.03,
        "West": 1.12,
    }

    category = rng.choice(
        categories,
        size=n_rows,
        p=[0.27, 0.23, 0.30, 0.20],
    )

    region = rng.choice(
        regions,
        size=n_rows,
        p=[0.24, 0.25, 0.26, 0.25],
    )

    segment = rng.choice(
        segments,
        size=n_rows,
        p=[0.58, 0.27, 0.15],
    )

    product = [rng.choice(products[item]) for item in category]

    units = rng.integers(1, 11, size=n_rows)

    # A small number of unusually large orders create realistic outliers.
    outlier_mask = rng.random(n_rows) < 0.015
    units[outlier_mask] = rng.integers(
        15, 36, size=outlier_mask.sum()
    )

    base_price = np.array(
        [category_prices[item] for item in category],
        dtype=float,
    )

    unit_price = base_price * rng.normal(1.0, 0.15, n_rows)
    unit_price = np.maximum(unit_price, 5)

    region_multiplier = np.array(
        [region_factors[item] for item in region]
    )

    gross_revenue = units * unit_price * region_multiplier

    discount_pct = rng.beta(2, 8, n_rows) * 0.45
    net_revenue = gross_revenue * (1 - discount_pct)

    marketing_spend = rng.gamma(shape=2.0, scale=12.0, size=n_rows)

    cost_rate = np.array(
        [category_cost_rates[item] for item in category]
    )

    cost = gross_revenue * cost_rate
    profit = net_revenue - cost - marketing_spend

    delivery_days = rng.poisson(lam=3.5, size=n_rows) + 1
    delivery_days = np.clip(delivery_days, 1, 14)

    # Satisfaction tends to decline with longer delivery times.
    satisfaction_score = (
        4.7
        - 0.12 * (delivery_days - 1)
        + 0.35 * discount_pct
        + rng.normal(0, 0.55, n_rows)
    )
    satisfaction_score = np.clip(
        satisfaction_score, 1, 5
    ).round(1)

    # Return probability increases slightly for longer deliveries.
    return_probability = (
        0.045 + 0.008 * (delivery_days > 7)
    )
    is_returned = rng.random(n_rows) < return_probability

    # Returned orders are recorded with zero retained revenue.
    net_revenue = np.where(is_returned, 0, net_revenue)
    profit = net_revenue - cost - marketing_spend

    df = pd.DataFrame({
        "order_id": [
            f"ORD-{i:06d}" for i in range(1, n_rows + 1)
        ],
        "order_date": rng.choice(dates, size=n_rows),
        "region": region,
        "customer_segment": segment,
        "category": category,
        "product": product,
        "units": units,
        "unit_price": unit_price.round(2),
        "discount_pct": (discount_pct * 100).round(2),
        "marketing_spend": marketing_spend.round(2),
        "delivery_days": delivery_days,
        "satisfaction_score": satisfaction_score,
        "is_returned": is_returned,
        "gross_revenue": gross_revenue.round(2),
        "net_revenue": net_revenue.round(2),
        "cost": cost.round(2),
        "profit": profit.round(2),
    })

    df["order_date"] = pd.to_datetime(df["order_date"])
    df = df.sort_values("order_date").reset_index(drop=True)

    return df


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    df = generate_dataset()

    df.to_csv(OUTPUT_FILE, index=False)

    print("=" * 55)
    print("DAY 16 — BUSINESS DATA GENERATION")
    print("=" * 55)
    print(f"Records generated: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Date range: {df['order_date'].min().date()} to "
          f"{df['order_date'].max().date()}")
    print(f"Total gross revenue: ${df['gross_revenue'].sum():,.2f}")
    print(f"Total net revenue: ${df['net_revenue'].sum():,.2f}")
    print(f"Total profit: ${df['profit'].sum():,.2f}")
    print(f"Returned orders: {df['is_returned'].sum():,}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"\nSaved dataset: {OUTPUT_FILE}")
    print("=" * 55)


if __name__ == "__main__":
    main()
