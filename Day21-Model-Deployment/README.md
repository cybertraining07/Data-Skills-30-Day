# Day 21 - Machine Learning Model Deployment

## Project Overview

This project demonstrates how to deploy a trained machine learning regression model as a REST API using FastAPI.

The API loads a trained Gradient Boosting Regressor and provides an endpoint for predicting retail net revenue from customer, product, pricing, and order information.

## Technical Stack

- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pytest
- HTTPX

## Model Performance

| Metric | Result |
|---|---:|
| Model | Gradient Boosting Regressor |
| Training records | 4,000 |
| Testing records | 1,000 |
| Test RMSE | 301.97 |
| Test MAE | 123.84 |
| Test R2 | 0.9451 |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Service health check |
| GET | `/metadata` | Model and feature information |
| POST | `/predict` | Generate a prediction |
| GET | `/docs` | Interactive Swagger documentation |

## Running the API

From the repository root:

```powershell
python -m pip install -r .\Day21-Model-Deployment\requirements.txt

python -m uvicorn api.main:app --app-dir ".\Day21-Model-Deployment" --host 127.0.0.1 --port 8000 --reload
```

Open `http://127.0.0.1:8000/docs` to access the interactive API documentation.

## Example Prediction Request

```json
{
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
  "product": "Monitor"
}
```

The API returns a predicted net revenue value, the model name, and a note explaining that the prediction uses the same monetary units as the training dataset.

## Input Validation

The API validates:

- Positive units and unit price
- Discount percentage between 0 and 100
- Valid month, quarter, and weekday ranges
- Valid order year
- Required categorical features
- Missing or unexpected request fields

Invalid inputs are rejected through request validation.

## Automated Testing

Run the test suite:

```powershell
python -m pytest .\Day21-Model-Deployment\tests\test_api.py -v
```

Current result: **15 tests passed**.

Tests cover API endpoints, prediction responses, metadata, health checks, and invalid input handling.

## Project Structure

```text
Day21-Model-Deployment/
|-- api/
|   |-- main.py
|-- models/
|   |-- best_ensemble_model.joblib
|-- tests/
|   |-- test_api.py
|-- outputs/
|-- docs/
|-- day21_main.py
|-- requirements.txt
|-- README.md

## Scope

This project demonstrates local model serving and API validation. It is not yet deployed to a public cloud hosting environment.

## Key Learning Outcomes

- Loading serialized machine learning models
- Building REST APIs for machine learning inference
- Designing and validating prediction request schemas
- Returning structured prediction responses
- Testing API endpoints and error handling
- Documenting model-serving workflows