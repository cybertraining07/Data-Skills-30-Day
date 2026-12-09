
import numpy as np
import pandas as pd

from day16_generate_data import generate_dataset
from day16_analysis import confidence_interval, detect_profit_outliers


def test_dataset_has_expected_shape():
    df = generate_dataset(500)

    assert len(df) == 500
    assert len(df.columns) == 17


def test_dataset_has_no_missing_values():
    df = generate_dataset(500)

    assert df.isna().sum().sum() == 0


def test_order_ids_are_unique():
    df = generate_dataset(500)

    assert df["order_id"].is_unique


def test_dataset_is_reproducible():
    first = generate_dataset(100)
    second = generate_dataset(100)

    pd.testing.assert_frame_equal(first, second)


def test_profit_calculation():
    df = generate_dataset(500)

    expected_profit = (
        df["net_revenue"]
        - df["cost"]
        - df["marketing_spend"]
    ).round(2)

    np.testing.assert_allclose(
        df["profit"],
        expected_profit,
        atol=0.01,
    )


def test_returned_orders_have_zero_net_revenue():
    df = generate_dataset(500)

    returned = df[df["is_returned"]]

    assert (returned["net_revenue"] == 0).all()


def test_confidence_interval_contains_sample_mean():
    values = [10, 12, 14, 16, 18, 20]

    mean, lower, upper = confidence_interval(values)

    assert mean == 15
    assert lower < mean < upper


def test_confidence_interval_handles_small_sample():
    mean, lower, upper = confidence_interval([10])

    assert mean == 10
    assert np.isnan(lower)
    assert np.isnan(upper)


def test_outlier_detection_identifies_extreme_values():
    df = pd.DataFrame({
        "profit": [10, 11, 12, 13, 14, 15, 16, 17, 18, 1000]
    })

    outliers, summary = detect_profit_outliers(df)

    assert len(outliers) >= 1
    assert summary["outlier_count"] == len(outliers)
    assert (outliers["profit"] == 1000).any()


def test_full_dataset_has_expected_date_range():
    df = generate_dataset(500)

    assert df["order_date"].min() >= pd.Timestamp("2024-01-01")
    assert df["order_date"].max() <= pd.Timestamp("2026-12-31")
