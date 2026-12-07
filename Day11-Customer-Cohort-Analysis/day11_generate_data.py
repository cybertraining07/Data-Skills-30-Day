
"""
Day 11: Customer Cohort Analysis
Generate realistic e-commerce customer and transaction data.
"""

from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

RANDOM_SEED = 42
NUM_CUSTOMERS = 1000

START_DATE = pd.Timestamp("2025-01-01")
END_DATE = pd.Timestamp("2025-12-31")

PRODUCT_CATEGORIES = [
    "Electronics",
    "Clothing",
    "Home & Kitchen",
    "Beauty",
    "Sports",
    "Books",
]

CATEGORY_PROBABILITIES = [0.18, 0.24, 0.20, 0.14, 0.12, 0.12]


def generate_customer_data(rng):
    """Generate customer profiles."""

    customer_ids = [
        f"CUST{number:05d}"
        for number in range(1, NUM_CUSTOMERS + 1)
    ]

    signup_days = rng.integers(
        0,
        (END_DATE - START_DATE).days + 1,
        size=NUM_CUSTOMERS,
    )

    signup_dates = START_DATE + pd.to_timedelta(
        signup_days, unit="D"
    )

    customers = pd.DataFrame({
        "customer_id": customer_ids,
        "signup_date": signup_dates,
        "country": rng.choice(
            ["Canada", "USA", "UK", "Australia"],
            size=NUM_CUSTOMERS,
            p=[0.45, 0.30, 0.15, 0.10],
        ),
        "acquisition_channel": rng.choice(
            ["Organic", "Social Media", "Email", "Paid Ads", "Referral"],
            size=NUM_CUSTOMERS,
            p=[0.25, 0.20, 0.15, 0.25, 0.15],
        ),
    })

    return customers


def generate_transactions(customers, rng):
    """Generate first and repeat purchases."""

    transactions = []
    order_number = 1

    for customer in customers.itertuples(index=False):

        # The first purchase occurs on or after signup.
        first_purchase = customer.signup_date + pd.Timedelta(
            days=int(rng.integers(0, 15))
        )

        if first_purchase > END_DATE:
            first_purchase = END_DATE

        purchase_dates = [first_purchase]

        # Generate repeat purchases in later months.
        for month_offset in range(1, 12):

            candidate_date = first_purchase + pd.DateOffset(
                months=month_offset
            )

            if candidate_date > END_DATE:
                break

            # Repeat purchase probability decreases over time.
            probability = 0.48 * np.exp(-0.09 * month_offset) + 0.08

            if rng.random() < probability:
                days = int(rng.integers(0, 20))

                purchase_date = candidate_date + pd.Timedelta(
                    days=days
                )

                if purchase_date <= END_DATE:
                    purchase_dates.append(purchase_date)

        for purchase_date in purchase_dates:

            category = rng.choice(
                PRODUCT_CATEGORIES,
                p=CATEGORY_PROBABILITIES,
            )

            quantity = int(rng.integers(1, 5))
            unit_price = round(float(rng.uniform(12, 350)), 2)
            discount = round(float(rng.choice(
                [0, 0.05, 0.10, 0.15, 0.20],
                p=[0.45, 0.15, 0.20, 0.12, 0.08],
            )), 2)

            revenue = round(
                quantity * unit_price * (1 - discount), 2
            )

            transactions.append({
                "order_id": f"ORD{order_number:07d}",
                "customer_id": customer.customer_id,
                "order_date": purchase_date,
                "product_category": category,
                "quantity": quantity,
                "unit_price": unit_price,
                "discount": discount,
                "revenue": revenue,
                "payment_method": rng.choice([
                    "Credit Card",
                    "Debit Card",
                    "PayPal",
                    "Bank Transfer",
                ]),
            })

            order_number += 1

    return pd.DataFrame(transactions)


def main():
    """Generate and save datasets."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(RANDOM_SEED)

    print("=" * 60)
    print("DAY 11: CUSTOMER COHORT ANALYSIS")
    print("DATA GENERATION")
    print("=" * 60)

    customers = generate_customer_data(rng)

    transactions = generate_transactions(customers, rng)

    customers.to_csv(
        DATA_DIR / "customers.csv",
        index=False,
    )

    transactions.to_csv(
        DATA_DIR / "transactions.csv",
        index=False,
    )

    print(f"\nCustomers generated: {len(customers):,}")
    print(f"Transactions generated: {len(transactions):,}")
    print(f"Unique purchasing customers: {transactions['customer_id'].nunique():,}")

    print(
        f"Total revenue: "
        f"${transactions['revenue'].sum():,.2f}"
    )

    print(
        f"Average order value: "
        f"${transactions['revenue'].mean():,.2f}"
    )

    print(
        f"Date range: "
        f"{transactions['order_date'].min().date()} "
        f"to {transactions['order_date'].max().date()}"
    )

    print("\nCategory distribution:")
    print(
        transactions["product_category"]
        .value_counts()
        .to_string()
    )

    print("\nSaved files:")
    print(DATA_DIR / "customers.csv")
    print(DATA_DIR / "transactions.csv")

    print("\nDATA GENERATION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
