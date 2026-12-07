
from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = DATA_DIR / "daily_sales.csv"


def generate_sales_data():
    """Generate two years of simulated daily e-commerce sales."""

    np.random.seed(42)

    dates = pd.date_range(
        start="2024-01-01",
        periods=730,
        freq="D"
    )

    df = pd.DataFrame({"date": dates})

    day_number = np.arange(len(df))

    # Long-term upward sales trend.
    trend = 4500 + (day_number * 4.5)

    # Weekly seasonality: stronger weekend sales.
    weekly_pattern = np.where(
        df["date"].dt.dayofweek >= 5,
        1.25,
        0.92
    )

    # Annual seasonality: stronger sales near year-end.
    annual_pattern = (
        1
        + 0.18 * np.sin(
            2 * np.pi * day_number / 365.25
        )
    )

    # Marketing campaigns on selected dates.
    campaign_effect = np.ones(len(df))

    campaign_dates = [
        "2024-03-15",
        "2024-06-15",
        "2024-09-15",
        "2024-11-29",
        "2024-12-25",
        "2025-03-15",
        "2025-06-15",
        "2025-09-15",
        "2025-11-28",
        "2025-12-25",
    ]

    for campaign_date in campaign_dates:
        campaign_date = pd.Timestamp(campaign_date)

        mask = (
            df["date"] >= campaign_date
        ) & (
            df["date"] <= campaign_date + pd.Timedelta(days=2)
        )

        campaign_effect[mask] = 1.65

    # Random daily variation.
    random_noise = np.random.normal(
        loc=1.0,
        scale=0.08,
        size=len(df)
    )

    revenue = (
        trend
        * weekly_pattern
        * annual_pattern
        * campaign_effect
        * random_noise
    )

    revenue = np.maximum(revenue, 100)

    # Orders and average order value.
    average_order_value = np.random.normal(
        loc=75,
        scale=8,
        size=len(df)
    )

    average_order_value = np.maximum(
        average_order_value,
        30
    )

    orders = np.maximum(
        np.round(revenue / average_order_value),
        1
    ).astype(int)

    actual_aov = revenue / orders

    units_per_order = np.random.uniform(
        1.1,
        2.0,
        size=len(df)
    )

    units_sold = np.maximum(
        np.round(orders * units_per_order),
        orders
    ).astype(int)

    df["revenue"] = np.round(revenue, 2)
    df["orders"] = orders
    df["units_sold"] = units_sold
    df["average_order_value"] = np.round(
        actual_aov,
        2
    )

    df["day_of_week"] = df["date"].dt.day_name()
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    df["is_weekend"] = (
        df["date"].dt.dayofweek >= 5
    ).astype(int)

    df["marketing_campaign"] = (
        campaign_effect > 1
    ).astype(int)

    df.to_csv(OUTPUT_FILE, index=False)

    print("=" * 60)
    print("DAY 13: TIME SERIES DATA GENERATION")
    print("=" * 60)

    print(f"\nTotal records: {len(df):,}")
    print(f"Start date: {df['date'].min().date()}")
    print(f"End date: {df['date'].max().date()}")

    print("\nDataset preview:")
    print(df.head(10).to_string(index=False))

    print("\nRevenue statistics:")
    print(df["revenue"].describe().round(2))

    print("\nTotal revenue: ${:,.2f}".format(
        df["revenue"].sum()
    ))

    print("\nMarketing campaign days:", int(
        df["marketing_campaign"].sum()
    ))

    print(f"\nDataset saved to: {OUTPUT_FILE}")
    print("=" * 60)

    return df


if __name__ == "__main__":
    generate_sales_data()
