
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import norm


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ab_test_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

sns.set_theme(style="whitegrid")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# LOAD DATA AND CALCULATE METRICS
# --------------------------------------------------

def load_data():
    """Load the experiment dataset."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    required = {"visitor_id", "group", "purchased"}

    if not required.issubset(df.columns):
        raise ValueError(
            f"Dataset must contain: {required}"
        )

    return df


def calculate_metrics(df):
    """Calculate group conversion metrics."""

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

    return summary


def calculate_confidence_interval(summary):
    """Calculate the 95% confidence interval for B minus A."""

    control = summary.loc["A"]
    treatment = summary.loc["B"]

    p_a = control["conversion_rate"]
    p_b = treatment["conversion_rate"]

    n_a = control["visitors"]
    n_b = treatment["visitors"]

    difference = p_b - p_a

    standard_error = np.sqrt(
        p_a * (1 - p_a) / n_a
        + p_b * (1 - p_b) / n_b
    )

    z_critical = norm.ppf(0.975)

    margin = z_critical * standard_error

    return difference, difference - margin, difference + margin


# --------------------------------------------------
# 1. CONVERSION RATE COMPARISON
# --------------------------------------------------

def plot_conversion_rates(summary):
    """Create a conversion rate comparison chart."""

    rates = summary["conversion_rate"] * 100

    fig, ax = plt.subplots(figsize=(9, 6))

    bars = ax.bar(
        ["Control (A)", "Treatment (B)"],
        rates.values,
        width=0.55,
    )

    ax.set_title(
        "A/B Testing: Conversion Rate Comparison",
        fontsize=15,
        fontweight="bold",
    )

    ax.set_ylabel("Conversion Rate (%)")
    ax.set_ylim(0, max(rates.values) * 1.3)

    for bar, value in zip(bars, rates.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.15,
            f"{value:.2f}%",
            ha="center",
            fontweight="bold",
        )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "conversion_rate_comparison.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)


# --------------------------------------------------
# 2. PURCHASE DISTRIBUTION
# --------------------------------------------------

def plot_purchase_distribution(df):
    """Compare purchase and non-purchase counts."""

    distribution = (
        df.groupby(["group", "purchased"])
        .size()
        .reset_index(name="count")
    )

    distribution["outcome"] = distribution["purchased"].map(
        {0: "No Purchase", 1: "Purchase"}
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    sns.barplot(
        data=distribution,
        x="group",
        y="count",
        hue="outcome",
        ax=ax,
    )

    ax.set_title(
        "Purchase Distribution by Experiment Group",
        fontsize=14,
        fontweight="bold",
    )

    ax.set_xlabel("Experiment Group")
    ax.set_ylabel("Number of Visitors")
    ax.legend(title="Outcome")

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "purchase_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)


# --------------------------------------------------
# 3. CONFIDENCE INTERVAL
# --------------------------------------------------

def plot_confidence_interval(summary):
    """Visualize the treatment effect and its 95% CI."""

    difference, lower, upper = (
        calculate_confidence_interval(summary)
    )

    difference *= 100
    lower *= 100
    upper *= 100

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.errorbar(
        difference,
        0,
        xerr=[
            [difference - lower],
            [upper - difference],
        ],
        fmt="o",
        capsize=9,
        markersize=9,
    )

    ax.axvline(
        0,
        linestyle="--",
        linewidth=1.5,
        label="No difference",
    )

    ax.set_title(
        "Treatment Effect with 95% Confidence Interval",
        fontsize=14,
        fontweight="bold",
    )

    ax.set_xlabel(
        "Conversion Rate Difference (Percentage Points)"
    )

    ax.set_yticks([])
    ax.legend()

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "confidence_interval.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)


# --------------------------------------------------
# 4. STATISTICAL SIGNIFICANCE
# --------------------------------------------------

def plot_statistical_significance(summary):
    """Visualize the p-value against the significance threshold."""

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

    z_score = (p_b - p_a) / standard_error

    p_value = 2 * norm.sf(abs(z_score))

    fig, ax = plt.subplots(figsize=(9, 5))

    bars = ax.bar(
        ["Observed p-value", "Significance threshold"],
        [p_value, 0.05],
    )

    ax.set_title(
        "Statistical Significance of the Experiment",
        fontsize=14,
        fontweight="bold",
    )

    ax.set_ylabel("P-value")
    ax.set_ylim(0, 0.07)

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.001,
            f"{bar.get_height():.4f}",
            ha="center",
            fontweight="bold",
        )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "statistical_significance.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)


# --------------------------------------------------
# 5. MAIN
# --------------------------------------------------

def main():
    """Generate all four A/B testing visualizations."""

    print("\nGenerating Day 12 visualizations...")

    df = load_data()
    summary = calculate_metrics(df)

    plot_conversion_rates(summary)
    print("Created conversion_rate_comparison.png")

    plot_purchase_distribution(df)
    print("Created purchase_distribution.png")

    plot_confidence_interval(summary)
    print("Created confidence_interval.png")

    plot_statistical_significance(summary)
    print("Created statistical_significance.png")

    print("\nAll four visualizations generated successfully.")
    print(f"Output directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
