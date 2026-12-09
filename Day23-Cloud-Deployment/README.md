
# Day 23 — Cloud Deployment of a Machine Learning API

## Project Overview

This project deploys a trained Gradient Boosting Regressor model through a FastAPI application using Docker and Render.

The API predicts retail net revenue from 12 input features and is publicly accessible through a cloud-hosted endpoint.

## Deployment Platform

- Cloud platform: Render
- Deployment type: Docker Web Service
- Runtime: Python 3.13
- Framework: FastAPI
- Server: Uvicorn
- Containerization: Docker
- GitHub branch: master
- Deployment status: Successfully deployed and verified

## Live Deployment

- **Public API:** https://retail-revenue-api-day23.onrender.com
- **Interactive API documentation:** https://retail-revenue-api-day23.onrender.com/docs
- **Health endpoint:** https://retail-revenue-api-day23.onrender.com/health

## Machine Learning Model

- Model: Gradient Boosting Regressor
- Prediction target: `net_revenue`
- Input features: 12
- Training records: 4,000
- Test records: 1,000
- Test RMSE: 301.97
- Test MAE: 123.84
- Test R²: 0.9451

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health` | Health and model status |
| GET | `/metadata` | Model metadata and evaluation metrics |
| POST | `/predict` | Generate a revenue prediction |
| GET | `/docs` | Interactive API documentation |

## Cloud Deployment Verification

The public Render deployment was tested successfully.

| Test | Result |
|---|---|
| Docker image build | Successful |
| Application startup | Successful |
| Public health endpoint | HTTP 200 |
| Model loading | Successful |
| API documentation | Accessible |
| Prediction request | HTTP 200 |
| Render health checks | Passing |

### Verified Prediction Request

```json
{
  "units": 5,
  "unit_price": 100.0,
  "discount_pct": 10.0,
  "marketing_spend": 500.0,
  "order_month": 12,
  "order_quarter": 4,
  "order_weekday": 1,
  "order_year": 2026,
  "region": "North",
  "customer_segment": "Consumer",
  "category": "Electronics",
  "product": "Laptop"
}
```

### Verified Prediction Response

```json
{
  "predicted_net_revenue": -227.32,
  "model_name": "Gradient Boosting Regressor",
  "currency_note": "Prediction uses the same monetary units as the training dataset."
}
```

**Model observation:** The regression model can produce negative predictions because its output is not constrained to non-negative values. This is a limitation to consider in future model improvement.

## Docker Configuration

The Dockerfile uses the hosting platform's `PORT` environment variable, with port 8000 as the local fallback.

```dockerfile
CMD ["sh", "-c", "uvicorn api.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

## Local Testing

Run the test suite:

```powershell
python -m pytest ".\Day23-Cloud-Deployment\tests" -v
```

Expected result:

- 15 tests passed.

## Key Skills Demonstrated

- Machine learning model deployment
- FastAPI development
- REST API development
- Docker containerization
- Cloud deployment with Render
- GitHub integration
- API health monitoring
- Model serving and inference
- Automated testing
- Production deployment verification

## Project Outcome

Successfully built, containerized, deployed, and verified a machine learning prediction API on Render.

The deployed service exposes a public prediction endpoint and interactive API documentation.

---

**Project:** Data Skills — 30-Day Practical Training  
**Day:** 23 of 30  
**Developer:** cybertraining07
