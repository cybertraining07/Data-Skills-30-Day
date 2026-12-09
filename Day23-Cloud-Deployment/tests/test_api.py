
"""
DAY 21 — FASTAPI AUTOMATED TEST SUITE
"""

from pathlib import Path
import sys
import math

import pytest
from fastapi.testclient import TestClient

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from api.main import app

client = TestClient(app)


@pytest.fixture
def valid_payload():
    return {
        "units": 5,
        "unit_price": 250,
        "discount_pct": 10,
        "marketing_spend": 100,
        "order_month": 6,
        "order_quarter": 2,
        "order_weekday": 2,
        "order_year": 2026,
        "region": "North",
        "customer_segment": "Corporate",
        "category": "Technology",
        "product": "Monitor",
    }


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model_loaded"] is True


def test_metadata_endpoint():
    response = client.get("/metadata")

    assert response.status_code == 200
    data = response.json()

    assert data["model_name"] == "Gradient Boosting Regressor"
    assert data["target"] == "net_revenue"
    assert data["input_features"] == 12


def test_prediction_success(valid_payload):
    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 200

    data = response.json()

    assert "predicted_net_revenue" in data
    assert data["model_name"] == "Gradient Boosting Regressor"
    assert math.isfinite(data["predicted_net_revenue"])


def test_prediction_is_numeric(valid_payload):
    response = client.post("/predict", json=valid_payload)

    prediction = response.json()["predicted_net_revenue"]

    assert isinstance(prediction, (int, float))


def test_prediction_response_has_currency_note(valid_payload):
    response = client.post("/predict", json=valid_payload)

    assert "currency_note" in response.json()


def test_zero_units_rejected(valid_payload):
    valid_payload["units"] = 0

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_negative_unit_price_rejected(valid_payload):
    valid_payload["unit_price"] = -10

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_discount_above_100_rejected(valid_payload):
    valid_payload["discount_pct"] = 110

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_invalid_month_rejected(valid_payload):
    valid_payload["order_month"] = 13

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_invalid_weekday_rejected(valid_payload):
    valid_payload["order_weekday"] = 7

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_missing_feature_rejected(valid_payload):
    del valid_payload["units"]

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_unexpected_feature_rejected(valid_payload):
    valid_payload["order_id"] = "ORD-1001"

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_negative_marketing_spend_rejected(valid_payload):
    valid_payload["marketing_spend"] = -50

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422


def test_discount_below_zero_rejected(valid_payload):
    valid_payload["discount_pct"] = -1

    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 422
