
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"


def test_dataset_has_730_records():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert len(df) == 730


def test_dataset_has_required_columns():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    required = {
        "date", "revenue", "orders", "units_sold",
        "average_order_value", "day_of_week", "month",
        "year", "is_weekend", "marketing_campaign",
    }
    assert required.issubset(df.columns)


def test_dataset_has_no_missing_values():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert df.isnull().sum().sum() == 0


def test_dates_are_unique_and_sorted():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv", parse_dates=["date"])
    assert df["date"].is_unique
    assert df["date"].is_monotonic_increasing


def test_revenue_is_positive():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert (df["revenue"] > 0).all()


def test_orders_and_units_are_positive():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert (df["orders"] > 0).all()
    assert (df["units_sold"] > 0).all()


def test_weekend_flag_is_binary():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert set(df["is_weekend"].unique()).issubset({0, 1})


def test_campaign_flag_is_binary():
    df = pd.read_csv(DATA_DIR / "daily_sales.csv")
    assert set(df["marketing_campaign"].unique()).issubset({0, 1})


def test_analysis_output_exists():
    assert (OUTPUT_DIR / "time_series_analysis.csv").exists()


def test_analysis_has_730_records():
    df = pd.read_csv(OUTPUT_DIR / "time_series_analysis.csv")
    assert len(df) == 730


def test_analysis_has_moving_averages():
    df = pd.read_csv(OUTPUT_DIR / "time_series_analysis.csv")
    required = {
        "revenue_7day_avg",
        "revenue_30day_avg",
        "revenue_90day_avg",
    }
    assert required.issubset(df.columns)


def test_analysis_has_rolling_statistics():
    df = pd.read_csv(OUTPUT_DIR / "time_series_analysis.csv")
    assert "rolling_30day_std" in df.columns


def test_decomposition_has_required_components():
    df = pd.read_csv(OUTPUT_DIR / "decomposition.csv")
    required = {"observed", "trend", "seasonal", "residual"}
    assert required.issubset(df.columns)


def test_decomposition_has_730_records():
    df = pd.read_csv(OUTPUT_DIR / "decomposition.csv")
    assert len(df) == 730


def test_forecast_comparison_has_three_models():
    df = pd.read_csv(OUTPUT_DIR / "forecast_model_comparison.csv")
    assert len(df) == 3
    assert set(df["Model"]) == {
        "Naive",
        "Moving Average",
        "Exponential Smoothing",
    }


def test_forecast_metrics_are_positive():
    df = pd.read_csv(OUTPUT_DIR / "forecast_model_comparison.csv")
    for metric in ["MAE", "RMSE", "MAPE"]:
        assert (df[metric] >= 0).all()


def test_forecast_results_have_146_records():
    df = pd.read_csv(OUTPUT_DIR / "sales_forecasts.csv")
    assert len(df) == 146


def test_forecast_results_have_all_predictions():
    df = pd.read_csv(OUTPUT_DIR / "sales_forecasts.csv")
    required = {
        "actual",
        "Naive",
        "Moving Average",
        "Exponential Smoothing",
    }
    assert required.issubset(df.columns)
    assert df[list(required)].notnull().all().all()


def test_all_four_visualizations_exist():
    expected = [
        "revenue_trend.png",
        "time_series_decomposition.png",
        "actual_vs_forecast.png",
        "model_performance.png",
    ]
    for filename in expected:
        assert (OUTPUT_DIR / filename).exists()


def test_excel_report_has_eight_sheets():
    report = OUTPUT_DIR / "Day13_Sales_Forecasting_Report.xlsx"
    workbook = load_workbook(report, read_only=False)
    expected = {
        "Executive Summary",
        "Daily Sales",
        "Time Series Analysis",
        "Sales Summary",
        "Weekday Analysis",
        "Monthly Analysis",
        "Model Comparison",
        "Forecast Results",
    }
    assert set(workbook.sheetnames) == expected


def test_excel_report_contains_model_chart():
    report = OUTPUT_DIR / "Day13_Sales_Forecasting_Report.xlsx"
    workbook = load_workbook(report)
    worksheet = workbook["Model Comparison"]
    assert len(worksheet._charts) >= 1
