
"""
Day 11: Customer Cohort Analysis
Calculate monthly customer retention by acquisition cohort.
"""

from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_transactions(file_path=None):
    """Load and validate transaction data."""

    if file_path is None:
        file_path = DATA_DIR / "transactions.csv"

    if not Path(file_path).exists():
        raise FileNotFoundError(
            f"Transaction file not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {
        "order_id",
        "customer_id",
        "order_date",
        "revenue",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    if df.empty:
        raise ValueError("Transaction dataset is empty.")

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce",
    )

    if df["order_date"].isna().any():
        raise ValueError(
            "Some transaction dates are invalid."
        )

    if df["customer_id"].isna().any():
        raise ValueError(
            "Customer IDs cannot be missing."
        )

    df["revenue"] = pd.to_numeric(
        df["revenue"],
        errors="coerce",
    )

    if df["revenue"].isna().any():
        raise ValueError(
            "Revenue contains invalid values."
        )

    return df


def assign_cohort(df):
    """
    Assign each customer to the month of their first purchase.
    """

    result = df.copy()

    result["order_month"] = (
        result["order_date"].dt.to_period("M")
    )

    first_purchase = (
        result.groupby("customer_id")["order_month"]
        .min()
        .rename("cohort_month")
    )

    result = result.join(
        first_purchase,
        on="customer_id",
    )

    return result


def calculate_cohort_index(df):
    """
    Calculate months elapsed since the customer's first
    purchase month.

    Cohort index 0 = first purchase month.
    Cohort index 1 = one month later.
    """

    result = df.copy()

    order_year = result["order_month"].dt.year
    order_month = result["order_month"].dt.month

    cohort_year = result["cohort_month"].dt.year
    cohort_month = result["cohort_month"].dt.month

    result["cohort_index"] = (
        (order_year - cohort_year) * 12
        + (order_month - cohort_month)
    )

    return result


def create_cohort_table(df):
    """
    Create a table containing unique active customers
    for every cohort and subsequent month.
    """

    required = {
        "customer_id",
        "cohort_month",
        "cohort_index",
    }

    if not required.issubset(df.columns):
        raise ValueError(
            "Data must first pass through assign_cohort "
            "and calculate_cohort_index."
        )

    cohort_table = df.pivot_table(
        index="cohort_month",
        columns="cohort_index",
        values="customer_id",
        aggfunc="nunique",
        fill_value=0,
    )

    cohort_table.index.name = "cohort_month"
    cohort_table.columns.name = "months_since_first_purchase"

    return cohort_table.sort_index()


def create_retention_matrix(cohort_table):
    """
    Calculate retention percentages.

    Retention = active customers in a period /
                original cohort size * 100
    """

    if cohort_table.empty:
        raise ValueError("Cohort table cannot be empty.")

    cohort_sizes = cohort_table.iloc[:, 0]

    if (cohort_sizes <= 0).any():
        raise ValueError(
            "Every cohort must have a positive size."
        )

    retention = cohort_table.div(
        cohort_sizes,
        axis=0,
    ) * 100

    return retention.round(2)


def create_cohort_summary(cohort_table, retention):
    """Create a business-friendly cohort summary."""

    summary = pd.DataFrame({
        "cohort_size": cohort_table.iloc[:, 0],
        "month_1_retention_pct": retention.get(
            1, pd.Series(index=retention.index, dtype=float)
        ),
        "month_3_retention_pct": retention.get(
            3, pd.Series(index=retention.index, dtype=float)
        ),
        "month_6_retention_pct": retention.get(
            6, pd.Series(index=retention.index, dtype=float)
        ),
    })

    summary.index.name = "cohort_month"

    return summary.round(2)


def main():
    """Run the complete cohort analysis."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 11: CUSTOMER COHORT ANALYSIS")
    print("COHORT RETENTION ENGINE")
    print("=" * 65)

    # Load transaction data.
    transactions = load_transactions()

    print(f"\nTransactions loaded: {len(transactions):,}")
    print(
        "Unique customers: "
        f"{transactions['customer_id'].nunique():,}"
    )

    # Assign customer cohorts.
    cohort_data = assign_cohort(transactions)

    # Calculate elapsed months.
    cohort_data = calculate_cohort_index(cohort_data)

    # Build cohort activity table.
    cohort_table = create_cohort_table(cohort_data)

    # Calculate retention percentages.
    retention = create_retention_matrix(cohort_table)

    # Generate cohort summary.
    summary = create_cohort_summary(
        cohort_table,
        retention,
    )

    # Save outputs.
    cohort_data.to_csv(
        OUTPUT_DIR / "cohort_transactions.csv",
        index=False,
    )

    cohort_table.to_csv(
        OUTPUT_DIR / "cohort_table.csv",
    )

    retention.to_csv(
        OUTPUT_DIR / "retention_matrix.csv",
    )

    summary.to_csv(
        OUTPUT_DIR / "cohort_summary.csv",
    )

    # Display results.
    print("\nCOHORT TABLE - ACTIVE CUSTOMERS")
    print("-" * 65)
    print(cohort_table.to_string())

    print("\nRETENTION MATRIX (%)")
    print("-" * 65)
    print(retention.to_string())

    print("\nCOHORT SUMMARY")
    print("-" * 65)
    print(summary.to_string())

    print("\nANALYSIS CHECKS")
    print("-" * 65)

    print(
        "Total customers across cohorts: "
        f"{int(cohort_table.iloc[:, 0].sum()):,}"
    )

    print(
        "Month 0 retention is 100%: "
        f"{(retention.iloc[:, 0] == 100).all()}"
    )

    print(
        "Maximum retention: "
        f"{retention.max().max():.2f}%"
    )

    print("\nSaved files:")
    print("outputs/cohort_transactions.csv")
    print("outputs/cohort_table.csv")
    print("outputs/retention_matrix.csv")
    print("outputs/cohort_summary.csv")

    print("\nCOHORT ANALYSIS COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
