
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ab_test_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
RESULTS_FILE = OUTPUT_DIR / "ab_test_results.csv"

ALPHA = 0.05
CONFIDENCE_LEVEL = 0.95


# --------------------------------------------------
# 1. LOAD EXPERIMENT DATA
# --------------------------------------------------

def load_experiment_data():
    """Load and validate the A/B testing dataset."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}. "
            "Run day12_generate_data.py first."
        )

    df = pd.read_csv(DATA_FILE)

    required_columns = {
        "visitor_id",
        "group",
        "purchased",
        "experiment_date",
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if not set(df["group"].unique()).issubset({"A", "B"}):
        raise ValueError("Experiment groups must be A or B.")

    if not set(df["purchased"].unique()).issubset({0, 1}):
        raise ValueError("Purchase values must be 0 or 1.")

    return df


# --------------------------------------------------
# 2. CALCULATE CONVERSION METRICS
# --------------------------------------------------

def calculate_conversion_metrics(df):
    """Calculate conversion metrics for groups A and B."""

    summary = (
        df.groupby("group")
        .agg(
            visitors=("visitor_id", "nunique"),
            purchases=("purchased", "sum"),
        )
    )

    summary["conversion_rate"] = (
        summary["purchases"] / summary["visitors"]
    )

    # Keep group names as the DataFrame index.
    summary.index.name = "group"

    return summary


# --------------------------------------------------
# 3. PERFORM TWO-PROPORTION Z-TEST
# --------------------------------------------------

def perform_ab_test(summary):
    """Perform a two-sided pooled two-proportion z-test."""

    control = summary.loc["A"]
    treatment = summary.loc["B"]

    n_a = int(control["visitors"])
    n_b = int(treatment["visitors"])

    x_a = int(control["purchases"])
    x_b = int(treatment["purchases"])

    p_a = x_a / n_a
    p_b = x_b / n_b

    pooled_rate = (x_a + x_b) / (n_a + n_b)

    standard_error = np.sqrt(
        pooled_rate
        * (1 - pooled_rate)
        * (1 / n_a + 1 / n_b)
    )

    if standard_error == 0:
        raise ValueError("Standard error is zero.")

    z_score = (p_b - p_a) / standard_error
    p_value = 2 * norm.sf(abs(z_score))

    return {
        "z_score": float(z_score),
        "p_value": float(p_value),
        "significant": bool(p_value < ALPHA),
    }


# --------------------------------------------------
# 4. CALCULATE 95% CONFIDENCE INTERVAL
# --------------------------------------------------

def calculate_confidence_interval(summary):
    """Calculate the unpooled Wald confidence interval for B - A."""

    control = summary.loc["A"]
    treatment = summary.loc["B"]

    n_a = int(control["visitors"])
    n_b = int(treatment["visitors"])

    p_a = float(control["conversion_rate"])
    p_b = float(treatment["conversion_rate"])

    difference = p_b - p_a

    standard_error = np.sqrt(
        (p_a * (1 - p_a) / n_a)
        + (p_b * (1 - p_b) / n_b)
    )

    z_critical = norm.ppf(
        1 - (1 - CONFIDENCE_LEVEL) / 2
    )

    margin_of_error = z_critical * standard_error

    ci_lower = difference - margin_of_error
    ci_upper = difference + margin_of_error

    return {
        "difference": float(difference),
        "ci_lower": float(ci_lower),
        "ci_upper": float(ci_upper),
        "lower_bound": float(ci_lower),
        "upper_bound": float(ci_upper),
        "confidence_level": CONFIDENCE_LEVEL,
    }


# --------------------------------------------------
# 5. CALCULATE BUSINESS IMPACT
# --------------------------------------------------

def calculate_business_impact(summary):
    """Estimate additional purchases and conversion lift."""

    control = summary.loc["A"]
    treatment = summary.loc["B"]

    control_rate = float(control["conversion_rate"])
    treatment_rate = float(treatment["conversion_rate"])

    visitors = int(treatment["visitors"])

    absolute_lift = treatment_rate - control_rate

    relative_lift = (
        (absolute_lift / control_rate) * 100
        if control_rate != 0
        else 0.0
    )

    additional_purchases = absolute_lift * visitors

    return {
        "absolute_lift": float(absolute_lift),
        "absolute_lift_percentage_points": float(
            absolute_lift * 100
        ),
        "relative_lift": float(relative_lift),
        "relative_lift_percentage": float(relative_lift),
        "additional_purchases": int(
            round(additional_purchases)
        ),
        "control_purchases": int(control["purchases"]),
        "treatment_purchases": int(treatment["purchases"]),
    }


# --------------------------------------------------
# 6. RUN COMPLETE ANALYSIS
# --------------------------------------------------

def run_analysis():
    """Run the complete A/B testing analysis."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_experiment_data()

    summary = calculate_conversion_metrics(df)

    test_results = perform_ab_test(summary)

    confidence_interval = calculate_confidence_interval(
        summary
    )

    business_impact = calculate_business_impact(summary)

    summary.to_csv(RESULTS_FILE)

    print("\n" + "=" * 60)
    print("DAY 12: A/B TESTING AND STATISTICAL ANALYSIS")
    print("=" * 60)

    print("\nCONVERSION METRICS")
    print(summary.to_string())

    print("\nSTATISTICAL TEST RESULTS")
    print(f"Z-score: {test_results['z_score']:.4f}")
    print(f"P-value: {test_results['p_value']:.6f}")
    print(f"Statistically significant: {test_results['significant']}")

    print("\n95% CONFIDENCE INTERVAL")
    print(f"Lower bound: {confidence_interval['ci_lower'] * 100:.4f}%")
    print(f"Upper bound: {confidence_interval['ci_upper'] * 100:.4f}%")

    print("\nBUSINESS IMPACT")
    print(
        f"Absolute lift: "
        f"{business_impact['absolute_lift_percentage_points']:.2f} "
        "percentage points"
    )
    print(f"Relative lift: {business_impact['relative_lift']:.2f}%")
    print(f"Additional purchases: {business_impact['additional_purchases']}")

    if test_results["significant"]:
        print(
            "\nConclusion: Reject the null hypothesis "
            "at the 5% significance level."
        )
    else:
        print(
            "\nConclusion: Do not reject the null hypothesis "
            "at the 5% significance level."
        )

    print("\nIMPORTANT:")
    print(
        "These results use simulated data. "
        "They do not establish a real-world business outcome."
    )

    print(f"\nResults saved to: {RESULTS_FILE}")
    print("=" * 60)

    return {
        "summary": summary,
        "test_results": test_results,
        "confidence_interval": confidence_interval,
        "business_impact": business_impact,
    }


if __name__ == "__main__":
    run_analysis()
