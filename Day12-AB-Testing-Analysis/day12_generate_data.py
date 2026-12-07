
from pathlib import Path

import numpy as np
import pandas as pd


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42
TOTAL_VISITORS = 10_000
GROUP_SIZE = TOTAL_VISITORS // 2

CONTROL_CONVERSION_RATE = 0.10
TREATMENT_CONVERSION_RATE = 0.115


# --------------------------------------------------
# GENERATE EXPERIMENT DATA
# --------------------------------------------------

def generate_experiment_data():
    """Generate reproducible A/B testing data."""

    rng = np.random.default_rng(RANDOM_SEED)

    control = pd.DataFrame({
        "visitor_id": [f"A{i:05d}" for i in range(1, GROUP_SIZE + 1)],
        "group": "A",
        "purchased": rng.binomial(
            1, CONTROL_CONVERSION_RATE, GROUP_SIZE
        ),
    })

    treatment = pd.DataFrame({
        "visitor_id": [f"B{i:05d}" for i in range(1, GROUP_SIZE + 1)],
        "group": "B",
        "purchased": rng.binomial(
            1, TREATMENT_CONVERSION_RATE, GROUP_SIZE
        ),
    })

    data = pd.concat(
        [control, treatment],
        ignore_index=True
    )

    data["experiment_date"] = pd.date_range(
        start="2026-01-01",
        periods=len(data),
        freq="min"
    )

    return data


# --------------------------------------------------
# SAVE DATA
# --------------------------------------------------

def main():
    data = generate_experiment_data()

    output_file = DATA_DIR / "ab_test_data.csv"

    data.to_csv(output_file, index=False)

    print("=" * 55)
    print("DAY 12: A/B TEST DATA GENERATION")
    print("=" * 55)

    print(f"\nTotal visitors: {len(data):,}")
    print(f"Control visitors: {(data['group'] == 'A').sum():,}")
    print(f"Treatment visitors: {(data['group'] == 'B').sum():,}")

    print("\nPurchase summary:")
    print(
        data.groupby("group")["purchased"]
        .agg(["count", "sum", "mean"])
    )

    print(f"\nDataset saved to: {output_file}")


if __name__ == "__main__":
    main()
