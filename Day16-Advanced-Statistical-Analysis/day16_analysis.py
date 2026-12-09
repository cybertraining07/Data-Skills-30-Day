
from pathlib import Path
import json

import numpy as np
import pandas as pd
from scipy import stats


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "business_performance_day16.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

ALPHA = 0.05
RANDOM_SEED = 42


def load_data() -> pd.DataFrame:
    """Load and validate the Day 16 dataset."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}. "
            "Run day16_generate_data.py first."
        )

    df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])

    required_columns = [
        "profit",
        "net_revenue",
        "delivery_days",
        "satisfaction_score",
        "discount_pct",
        "customer_segment",
        "category",
        "region",
        "is_returned",
    ]

    missing = set(required_columns) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    return df


def confidence_interval(values, confidence=0.95):
    """Calculate a t-based confidence interval for the mean."""
    values = pd.Series(values).dropna().astype(float)

    n = len(values)
    mean = values.mean()

    if n < 2:
        return mean, np.nan, np.nan

    standard_error = stats.sem(values)
    margin = stats.t.ppf(
        (1 + confidence) / 2,
        df=n - 1,
    ) * standard_error

    return mean, mean - margin, mean + margin


def calculate_descriptive_statistics(df):
    """Calculate descriptive statistics for key numeric variables."""
    columns = [
        "gross_revenue",
        "net_revenue",
        "profit",
        "units",
        "discount_pct",
        "marketing_spend",
        "delivery_days",
        "satisfaction_score",
    ]

    result = df[columns].describe().T
    result["median"] = df[columns].median()
    result["skewness"] = df[columns].skew()
    result["kurtosis"] = df[columns].kurtosis()

    result.to_csv(OUTPUT_DIR / "descriptive_statistics.csv")

    return result


def calculate_confidence_intervals(df):
    """Estimate 95% confidence intervals for important business metrics."""
    metrics = [
        "gross_revenue",
        "net_revenue",
        "profit",
        "satisfaction_score",
        "delivery_days",
    ]

    rows = []

    for metric in metrics:
        mean, lower, upper = confidence_interval(df[metric])

        rows.append({
            "metric": metric,
            "sample_size": df[metric].count(),
            "sample_mean": mean,
            "confidence_level": 0.95,
            "lower_95_ci": lower,
            "upper_95_ci": upper,
        })

    result = pd.DataFrame(rows)
    result.to_csv(
        OUTPUT_DIR / "confidence_intervals.csv",
        index=False,
    )

    return result


def calculate_correlations(df):
    """Calculate Pearson correlations and their p-values."""
    columns = [
        "profit",
        "net_revenue",
        "discount_pct",
        "delivery_days",
        "satisfaction_score",
        "marketing_spend",
        "units",
    ]

    rows = []

    for i, first in enumerate(columns):
        for second in columns[i + 1:]:
            clean = df[[first, second]].dropna()

            correlation, p_value = stats.pearsonr(
                clean[first],
                clean[second],
            )

            rows.append({
                "variable_1": first,
                "variable_2": second,
                "pearson_r": correlation,
                "p_value": p_value,
                "significant_at_0_05": p_value < ALPHA,
            })

    result = pd.DataFrame(rows)
    result.to_csv(
        OUTPUT_DIR / "correlation_analysis.csv",
        index=False,
    )

    return result


def perform_hypothesis_tests(df):
    """
    Perform statistical tests:
    1. Correlation between delivery time and satisfaction.
    2. Profit differences across customer segments.
    3. Return-rate differences across regions.
    4. Profit differences between high- and low-discount orders.
    """
    results = []

    # Test 1: Delivery time and satisfaction.
    correlation, p_value = stats.pearsonr(
        df["delivery_days"],
        df["satisfaction_score"],
    )

    results.append({
        "test": "Delivery time vs satisfaction",
        "method": "Pearson correlation",
        "statistic": correlation,
        "p_value": p_value,
        "significant_at_0_05": p_value < ALPHA,
        "interpretation": (
            "Evidence of a linear relationship."
            if p_value < ALPHA
            else "Insufficient evidence of a linear relationship."
        ),
    })

    # Test 2: Compare profit across customer segments.
    segment_groups = [
        group["profit"].values
        for _, group in df.groupby("customer_segment")
    ]

    statistic, p_value = stats.f_oneway(*segment_groups)

    results.append({
        "test": "Profit across customer segments",
        "method": "One-way ANOVA",
        "statistic": statistic,
        "p_value": p_value,
        "significant_at_0_05": p_value < ALPHA,
        "interpretation": (
            "At least one segment mean differs."
            if p_value < ALPHA
            else "No statistically significant mean difference detected."
        ),
    })

    # Test 3: Are return rates associated with region?
    contingency = pd.crosstab(
        df["region"],
        df["is_returned"],
    )

    chi2, p_value, degrees_freedom, _ = (
        stats.chi2_contingency(contingency)
    )

    results.append({
        "test": "Returns vs region",
        "method": "Chi-square test of independence",
        "statistic": chi2,
        "p_value": p_value,
        "significant_at_0_05": p_value < ALPHA,
        "interpretation": (
            "Evidence of an association between region and returns."
            if p_value < ALPHA
            else "No statistically significant regional association detected."
        ),
    })

    # Test 4: Compare profit for high- and low-discount orders.
    high_discount = df.loc[
        df["discount_pct"] >= 15, "profit"
    ].dropna()

    low_discount = df.loc[
        df["discount_pct"] < 15, "profit"
    ].dropna()

    statistic, p_value = stats.ttest_ind(
        high_discount,
        low_discount,
        equal_var=False,
    )

    results.append({
        "test": "High vs low discount profit",
        "method": "Welch independent samples t-test",
        "statistic": statistic,
        "p_value": p_value,
        "significant_at_0_05": p_value < ALPHA,
        "interpretation": (
            "Evidence of a difference in average profit."
            if p_value < ALPHA
            else "No statistically significant difference detected."
        ),
    })

    result = pd.DataFrame(results)
    result.to_csv(
        OUTPUT_DIR / "hypothesis_tests.csv",
        index=False,
    )

    return result


def detect_profit_outliers(df):
    """Detect profit outliers using the IQR method."""
    q1 = df["profit"].quantile(0.25)
    q3 = df["profit"].quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = df.loc[
        (df["profit"] < lower_bound)
        | (df["profit"] > upper_bound)
    ].copy()

    outliers["outlier_type"] = np.where(
        outliers["profit"] < lower_bound,
        "Lower outlier",
        "Upper outlier",
    )

    outliers.to_csv(
        OUTPUT_DIR / "profit_outliers.csv",
        index=False,
    )

    summary = {
        "method": "Interquartile Range (IQR)",
        "q1": float(q1),
        "q3": float(q3),
        "iqr": float(iqr),
        "lower_bound": float(lower_bound),
        "upper_bound": float(upper_bound),
        "outlier_count": int(len(outliers)),
        "outlier_percentage": float(
            len(outliers) / len(df) * 100
        ),
    }

    return outliers, summary


def analyze_business_performance(df):
    """Create segment, category, and regional summaries."""
    summaries = {}

    for column in [
        "region",
        "customer_segment",
        "category",
    ]:
        summary = (
            df.groupby(column)
            .agg(
                orders=("order_id", "count"),
                gross_revenue=("gross_revenue", "sum"),
                net_revenue=("net_revenue", "sum"),
                profit=("profit", "sum"),
                average_profit=("profit", "mean"),
                average_discount=("discount_pct", "mean"),
                return_rate=("is_returned", "mean"),
            )
            .reset_index()
        )

        summary["return_rate"] *= 100

        filename = f"{column}_performance.csv"
        summary.to_csv(
            OUTPUT_DIR / filename,
            index=False,
        )

        summaries[column] = summary

    return summaries


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("DAY 16 — ADVANCED STATISTICAL ANALYSIS")
    print("=" * 65)

    df = load_data()

    print(f"\nDataset records: {len(df):,}")
    print(f"Missing values: {df.isna().sum().sum()}")

    descriptive = calculate_descriptive_statistics(df)
    intervals = calculate_confidence_intervals(df)
    correlations = calculate_correlations(df)
    hypothesis_tests = perform_hypothesis_tests(df)
    outliers, outlier_summary = detect_profit_outliers(df)
    summaries = analyze_business_performance(df)

    overall_mean, overall_lower, overall_upper = (
        confidence_interval(df["profit"])
    )

    report = {
        "dataset": {
            "records": int(len(df)),
            "columns": int(len(df.columns)),
            "missing_values": int(df.isna().sum().sum()),
        },
        "business_metrics": {
            "gross_revenue": float(df["gross_revenue"].sum()),
            "net_revenue": float(df["net_revenue"].sum()),
            "total_profit": float(df["profit"].sum()),
            "average_profit_per_order": float(df["profit"].mean()),
            "return_count": int(df["is_returned"].sum()),
            "return_rate_percent": float(
                df["is_returned"].mean() * 100
            ),
        },
        "profit_confidence_interval": {
            "mean": float(overall_mean),
            "lower_95": float(overall_lower),
            "upper_95": float(overall_upper),
        },
        "profit_outliers": outlier_summary,
        "hypothesis_test_count": int(len(hypothesis_tests)),
        "significant_hypothesis_tests": int(
            hypothesis_tests["significant_at_0_05"].sum()
        ),
        "correlation_pairs": int(len(correlations)),
        "descriptive_variables": int(len(descriptive)),
        "business_summary_groups": list(summaries.keys()),
    }

    with open(
        OUTPUT_DIR / "statistical_analysis_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(report, file, indent=4)

    print("\nBUSINESS METRICS")
    print("-" * 65)
    for key, value in report["business_metrics"].items():
        print(f"{key}: {value:,.2f}")

    print("\n95% CONFIDENCE INTERVAL — AVERAGE PROFIT")
    print("-" * 65)
    print(f"Mean: ${overall_mean:,.2f}")
    print(f"Lower bound: ${overall_lower:,.2f}")
    print(f"Upper bound: ${overall_upper:,.2f}")

    print("\nHYPOTHESIS TEST RESULTS")
    print("-" * 65)
    print(
        hypothesis_tests[
            ["test", "p_value", "significant_at_0_05"]
        ].to_string(index=False)
    )

    print("\nPROFIT OUTLIERS")
    print("-" * 65)
    print(f"Outlier count: {len(outliers):,}")
    print(
        f"Outlier percentage: "
        f"{outlier_summary['outlier_percentage']:.2f}%"
    )

    print("\nAnalysis files saved to:")
    print(OUTPUT_DIR)
    print("=" * 65)


if __name__ == "__main__":
    main()
