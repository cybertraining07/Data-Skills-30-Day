
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "daily_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    return df.sort_values("date").set_index("date")


def calculate_metrics(actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100

    return {
        "MAE": mae,
        "RMSE": rmse,
        "MAPE": mape,
    }


def forecast_sales(df):
    series = df["revenue"].astype(float)

    split_index = int(len(series) * 0.8)
    train = series.iloc[:split_index]
    test = series.iloc[split_index:]

    forecasts = {}

    # Model 1: Naive forecast
    forecasts["Naive"] = np.repeat(
        train.iloc[-1], len(test)
    )

    # Model 2: Moving average forecast
    moving_average = train.tail(7).mean()
    forecasts["Moving Average"] = np.repeat(
        moving_average, len(test)
    )

    # Model 3: Holt-Winters exponential smoothing
    model = ExponentialSmoothing(
        train,
        trend="add",
        seasonal="add",
        seasonal_periods=7,
        initialization_method="estimated",
    )

    fitted_model = model.fit(optimized=True)

    forecasts["Exponential Smoothing"] = (
        fitted_model.forecast(len(test)).to_numpy()
    )

    # Evaluate all models
    results = []
    forecast_df = pd.DataFrame(index=test.index)
    forecast_df["actual"] = test.values

    for model_name, predictions in forecasts.items():
        predictions = np.asarray(predictions)
        forecast_df[model_name] = predictions

        metrics = calculate_metrics(
            test.to_numpy(),
            predictions,
        )

        results.append({
            "Model": model_name,
            **metrics,
        })

    results_df = pd.DataFrame(results).sort_values("RMSE")

    return results_df, forecast_df, train, test


def main():
    print("=" * 65)
    print("DAY 13: SALES FORECASTING")
    print("=" * 65)

    df = load_data()

    results, forecast_df, train, test = forecast_sales(df)

    results.to_csv(OUTPUT_DIR / "forecast_model_comparison.csv")
    forecast_df.to_csv(OUTPUT_DIR / "sales_forecasts.csv")

    print("\nDATA SPLIT")
    print("-" * 65)
    print(f"Training records: {len(train)}")
    print(f"Testing records: {len(test)}")
    print(f"Training period: {train.index.min().date()} to {train.index.max().date()}")
    print(f"Testing period: {test.index.min().date()} to {test.index.max().date()}")

    print("\nMODEL PERFORMANCE")
    print("-" * 65)
    print(results.round(2).to_string(index=False))

    best_model = results.iloc[0]

    print("\nBEST PERFORMING MODEL")
    print("-" * 65)
    print("Model:", best_model["Model"])
    print(f"MAE: ${best_model['MAE']:,.2f}")
    print(f"RMSE: ${best_model['RMSE']:,.2f}")
    print(f"MAPE: {best_model['MAPE']:.2f}%")

    print("\nForecast results saved to:", OUTPUT_DIR)
    print("=" * 65)


if __name__ == "__main__":
    main()
