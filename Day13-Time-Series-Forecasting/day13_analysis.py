
from pathlib import Path

import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "daily_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_sales_data():
    """Load daily sales data and prepare the date index."""
    df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    df = df.sort_values("date").set_index("date")
    return df


def analyze_time_series(df):
    """Calculate trend, rolling statistics, and seasonal patterns."""
    df = df.copy()

    # Moving averages
    df["revenue_7day_avg"] = df["revenue"].rolling(window=7).mean()
    df["revenue_30day_avg"] = df["revenue"].rolling(window=30).mean()
    df["revenue_90day_avg"] = df["revenue"].rolling(window=90).mean()

    # Rolling statistics
    df["rolling_30day_std"] = df["revenue"].rolling(window=30).std()

    # Daily revenue changes
    df["revenue_change"] = df["revenue"].diff()
    df["revenue_pct_change"] = df["revenue"].pct_change() * 100

    # Time-based features
    df["day_number"] = range(len(df))
    df["quarter"] = df.index.quarter
    df["week_number"] = df.index.isocalendar().week.astype(int)

    return df


def calculate_summary(df):
    """Generate key business and time-series statistics."""
    summary = {
        "total_revenue": df["revenue"].sum(),
        "average_daily_revenue": df["revenue"].mean(),
        "median_daily_revenue": df["revenue"].median(),
        "minimum_daily_revenue": df["revenue"].min(),
        "maximum_daily_revenue": df["revenue"].max(),
        "total_orders": df["orders"].sum(),
        "total_units_sold": df["units_sold"].sum(),
        "average_daily_orders": df["orders"].mean(),
        "revenue_std": df["revenue"].std(),
        "weekend_average_revenue": df.loc[
            df["is_weekend"] == 1, "revenue"
        ].mean(),
        "weekday_average_revenue": df.loc[
            df["is_weekend"] == 0, "revenue"
        ].mean(),
        "campaign_average_revenue": df.loc[
            df["marketing_campaign"] == 1, "revenue"
        ].mean(),
        "non_campaign_average_revenue": df.loc[
            df["marketing_campaign"] == 0, "revenue"
        ].mean(),
    }

    return pd.Series(summary, name="value")


def analyze_seasonality(df):
    """Calculate average revenue by weekday and month."""
    weekday_analysis = df.groupby(
        df.index.day_name()
    )["revenue"].mean()

    month_analysis = df.groupby(
        df.index.month
    )["revenue"].mean()

    return weekday_analysis, month_analysis


def decompose_time_series(df):
    """Separate revenue into trend, seasonal, and residual components."""
    decomposition = seasonal_decompose(
        df["revenue"],
        model="additive",
        period=7,
        extrapolate_trend="freq",
    )

    components = pd.DataFrame({
        "observed": decomposition.observed,
        "trend": decomposition.trend,
        "seasonal": decomposition.seasonal,
        "residual": decomposition.resid,
    })

    return components


def main():
    print("=" * 65)
    print("DAY 13: TIME SERIES ANALYSIS")
    print("=" * 65)

    df = load_sales_data()
    analyzed_df = analyze_time_series(df)

    summary = calculate_summary(df)
    weekday_analysis, month_analysis = analyze_seasonality(df)
    decomposition = decompose_time_series(df)

    analyzed_df.to_csv(OUTPUT_DIR / "time_series_analysis.csv")
    summary.to_csv(OUTPUT_DIR / "sales_summary.csv")
    weekday_analysis.to_csv(OUTPUT_DIR / "weekday_analysis.csv")
    month_analysis.to_csv(OUTPUT_DIR / "monthly_analysis.csv")
    decomposition.to_csv(OUTPUT_DIR / "decomposition.csv")

    print("\nBUSINESS SUMMARY")
    print("-" * 65)
    print(summary.round(2).to_string())

    print("\nAVERAGE REVENUE BY WEEKDAY")
    print("-" * 65)
    print(weekday_analysis.round(2).to_string())

    print("\nAVERAGE REVENUE BY MONTH")
    print("-" * 65)
    print(month_analysis.round(2).to_string())

    print("\nANALYSIS OUTPUTS")
    print("-" * 65)
    print("Analyzed records:", len(analyzed_df))
    print("Analysis columns:", len(analyzed_df.columns))
    print("Decomposition rows:", len(decomposition))
    print("Saved results to:", OUTPUT_DIR)
    print("=" * 65)


if __name__ == "__main__":
    main()
