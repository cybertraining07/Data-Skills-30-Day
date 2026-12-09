
"""
DAY 21 — MACHINE LEARNING MODEL DEPLOYMENT
FastAPI service for retail net revenue prediction.
"""

from pathlib import Path
from typing import Annotated

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field


# ---------------------------------------------------------
# PATHS AND MODEL LOADING
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "best_ensemble_model.joblib"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)


# ---------------------------------------------------------
# API INITIALIZATION
# ---------------------------------------------------------

app = FastAPI(
    title="Retail Net Revenue Prediction API",
    description=(
        "A machine learning API that predicts retail "
        "transaction net revenue using a trained "
        "Gradient Boosting regression pipeline."
    ),
    version="1.0.0",
)


# ---------------------------------------------------------
# INPUT VALIDATION
# ---------------------------------------------------------

class PredictionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    units: Annotated[int, Field(gt=0)]
    unit_price: Annotated[float, Field(gt=0)]
    discount_pct: Annotated[float, Field(ge=0, le=100)]
    marketing_spend: Annotated[float, Field(ge=0)]

    order_month: Annotated[int, Field(ge=1, le=12)]
    order_quarter: Annotated[int, Field(ge=1, le=4)]
    order_weekday: Annotated[int, Field(ge=0, le=6)]
    order_year: Annotated[int, Field(ge=2000, le=2100)]

    region: Annotated[str, Field(min_length=1, max_length=100)]
    customer_segment: Annotated[str, Field(min_length=1, max_length=100)]
    category: Annotated[str, Field(min_length=1, max_length=100)]
    product: Annotated[str, Field(min_length=1, max_length=100)]


class PredictionResponse(BaseModel):
    predicted_net_revenue: float
    model_name: str
    currency_note: str


# ---------------------------------------------------------
# API ENDPOINTS
# ---------------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "Retail Net Revenue Prediction API",
        "status": "running",
        "version": app.version,
        "documentation": "/docs",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
    }


@app.get("/metadata")
def metadata():
    return {
        "model_name": "Gradient Boosting Regressor",
        "target": "net_revenue",
        "input_features": 12,
        "training_records": 4000,
        "test_records": 1000,
        "test_rmse": 301.97,
        "test_mae": 123.84,
        "test_r2": 0.9451,
    }


@app.post(
    "/predict",
    response_model=PredictionResponse,
)
def predict(data: PredictionInput):
    try:
        input_data = pd.DataFrame(
            [data.model_dump()]
        )

        prediction = model.predict(input_data)[0]

        return PredictionResponse(
            predicted_net_revenue=round(float(prediction), 2),
            model_name="Gradient Boosting Regressor",
            currency_note=(
                "Prediction uses the same monetary units "
                "as the training dataset."
            ),
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(exc)}",
        ) from exc
