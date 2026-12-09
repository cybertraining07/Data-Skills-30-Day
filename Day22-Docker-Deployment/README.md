\# Day 22 — Docker Deployment of a Machine Learning API



\## Project Overview



This project containerizes the Day 21 Retail Net Revenue Prediction API using Docker. It packages a trained Gradient Boosting Regressor, FastAPI application, and Python dependencies into a portable Docker image.



The API supports real-time prediction requests, model health checks, metadata retrieval, and interactive Swagger documentation.



\## Project Structure



```text

Day22-Docker-Deployment/

├── api/

│   └── main.py

├── models/

│   └── best\_ensemble\_model.joblib

├── tests/

│   └── test\_api.py

├── docs/

├── outputs/

├── .dockerignore

├── Dockerfile

├── requirements.txt

└── README.md

```



\## Technology Stack



\- Python 3.13

\- FastAPI

\- Scikit-learn

\- Pandas

\- Joblib

\- Docker

\- Uvicorn

\- Pytest



\## Machine Learning Model



\*\*Model:\*\* Gradient Boosting Regressor



\*\*Prediction target:\*\* `net\_revenue`



| Metric | Result |

|---|---:|

| Training records | 4,000 |

| Test records | 1,000 |

| Input features | 12 |

| RMSE | 301.97 |

| MAE | 123.84 |

| R² | 0.9451 |



\## Docker Image



Image name:



`retail-revenue-api:day22`



Base image:



`python:3.13-slim`



The Docker image uses a non-root application user and exposes port 8000.



\### Build the Docker Image



Run from the repository root:



```powershell

docker build -t retail-revenue-api:day22 .\\Day22-Docker-Deployment

```



\### Run the Container



```powershell

docker run -d --name retail-revenue-api -p 8000:8000 retail-revenue-api:day22

```



\### Verify Container Status



```powershell

docker ps

```



\### Access API Documentation



Open:



http://127.0.0.1:8000/docs



\## API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | API information |

| GET | `/health` | Application and model health |

| GET | `/metadata` | Model information and evaluation metrics |

| POST | `/predict` | Predict retail net revenue |



\## Prediction Input Features



The API validates 12 input features:



1\. `units`

2\. `unit\_price`

3\. `discount\_pct`

4\. `marketing\_spend`

5\. `order\_month`

6\. `order\_quarter`

7\. `order\_weekday`

8\. `order\_year`

9\. `region`

10\. `customer\_segment`

11\. `category`

12\. `product`



Pydantic validation rejects missing fields, unexpected fields, and invalid numerical values.



\## Testing



Run the test suite from the Day22 directory:



```powershell

python -m pytest tests/ -v

```



\*\*Test results:\*\*

\- 15 tests passed

\- 0 test failures

\- 1 non-blocking Starlette/httpx deprecation warning



\## Container Verification



The following checks were completed successfully:



\- Docker image built successfully.

\- Container started successfully.

\- Health endpoint returned `healthy`.

\- Trained model loaded successfully inside the container.

\- Metadata endpoint returned model evaluation metrics.

\- Prediction endpoint generated a prediction successfully.

\- Swagger documentation opened successfully.

\- Container logs confirmed successful API requests.

\- Container stopped cleanly.



\## Key Engineering Skills Demonstrated



\- Machine learning model deployment

\- Docker image creation and containerization

\- FastAPI application packaging

\- Dependency management

\- Container security fundamentals

\- REST API validation

\- Automated testing with Pytest

\- Model artifact management

\- Application logging and health monitoring



\## Project Outcome



Successfully packaged and executed a trained machine learning prediction service inside a Docker container.



This project demonstrates the ability to move a machine learning API from a local Python environment into a reproducible containerized deployment environment.



\*\*Project status:\*\* Completed — Day 22 of the 30-Day Data Skills Training Program.



