from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_PATH = BASE_DIR / "data" / "customer_churn.csv"

RANDOM_SEED = 42
N_CUSTOMERS = 5000


def generate_dataset():
    rng = np.random.default_rng(RANDOM_SEED)

    customer_ids = [
        f"CUST{i:05d}" for i in range(1, N_CUSTOMERS + 1)
    ]

    age = rng.integers(18, 81, N_CUSTOMERS)
    tenure_months = rng.integers(1, 73, N_CUSTOMERS)

    contract = rng.choice(
        ["Month-to-month", "One year", "Two year"],
        N_CUSTOMERS,
        p=[0.55, 0.25, 0.20],
    )

    internet_service = rng.choice(
        ["Fiber optic", "DSL", "No internet"],
        N_CUSTOMERS,
        p=[0.48, 0.37, 0.15],
    )

    payment_method = rng.choice(
        [
            "Electronic check",
            "Credit card",
            "Bank transfer",
            "Mailed check",
        ],
        N_CUSTOMERS,
        p=[0.35, 0.25, 0.25, 0.15],
    )

    support_tickets = rng.poisson(1.8, N_CUSTOMERS)

    monthly_charges = np.round(
        rng.uniform(25, 120, N_CUSTOMERS), 2
    )

    paperless_billing = rng.choice(
        ["Yes", "No"],
        N_CUSTOMERS,
        p=[0.70, 0.30],
    )

    dependents = rng.choice(
        ["Yes", "No"],
        N_CUSTOMERS,
        p=[0.35, 0.65],
    )

    # Apply a tenure-based loyalty discount.
    monthly_charges = np.round(
        np.clip(
            monthly_charges - (tenure_months * 0.12),
            20,
            120,
        ),
        2,
    )

    # Calculate cumulative customer charges.
    total_charges = np.round(
        monthly_charges * tenure_months
        + rng.normal(0, 35, N_CUSTOMERS),
        2,
    )

    # Prevent zero or negative total charges.
    minimum_charges = monthly_charges * tenure_months

    total_charges = np.round(
        np.maximum(
            total_charges,
            minimum_charges * 0.5,
        ),
        2,
    )

    # Generate realistic customer churn probabilities.
    churn_score = (
        -1.4
        + (contract == "Month-to-month") * 1.15
        + (contract == "One year") * 0.25
        + (payment_method == "Electronic check") * 0.45
        + (internet_service == "Fiber optic") * 0.30
        + (support_tickets >= 3) * 0.65
        + (tenure_months <= 12) * 0.85
        + (monthly_charges >= 85) * 0.35
        + (paperless_billing == "Yes") * 0.12
        - (contract == "Two year") * 1.10
        - (dependents == "Yes") * 0.25
    )

    churn_probability = 1 / (1 + np.exp(-churn_score))

    churn = rng.binomial(
        1,
        churn_probability,
    )

    data = pd.DataFrame({
        "customer_id": customer_ids,
        "age": age,
        "tenure_months": tenure_months,
        "contract": contract,
        "internet_service": internet_service,
        "payment_method": payment_method,
        "support_tickets": support_tickets,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "paperless_billing": paperless_billing,
        "dependents": dependents,
        "churn": churn,
    })

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    data.to_csv(
        OUTPUT_PATH,
        index=False,
    )

    print("\nCUSTOMER CHURN DATASET GENERATED")
    print("-" * 45)
    print(f"Total customers: {len(data):,}")
    print(f"Total columns: {len(data.columns)}")
    print(f"Missing values: {data.isna().sum().sum()}")
    print(
        "Duplicate customer IDs: "
        f"{data['customer_id'].duplicated().sum()}"
    )
    print(f"Churned customers: {data['churn'].sum():,}")
    print(
        "Retained customers: "
        f"{(data['churn'] == 0).sum():,}"
    )
    print(f"Churn rate: {data['churn'].mean() * 100:.2f}%")
    print(
        "Minimum total charges: "
        f"${data['total_charges'].min():.2f}"
    )
    print(f"Dataset: {OUTPUT_PATH}")

    print("\nDATASET PREVIEW")
    print(data.head().to_string(index=False))


if __name__ == "__main__":
    generate_dataset()