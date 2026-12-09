\# Day 23 — Cloud Deployment of a Machine Learning API



\## Project Overview



This project prepares and verifies a Dockerized machine learning prediction API for cloud hosting using Render.



The application serves a trained Gradient Boosting Regressor through FastAPI. The Docker container supports dynamic port configuration through the `PORT` environment variable.



\## Technology Stack



\- Python 3.13

\- FastAPI

\- Scikit-learn

\- Docker

\- Uvicorn

\- Joblib

\- Pytest

\- Render



\## Project Structure



```text

Day23-Cloud-Deployment/

├── api/

│   └── main.py

├── models/

│   └── best\_ensemble\_model.joblib

├── tests/

│   └── test\_api.py

├── outputs/

├── docs/

├── .dockerignore

├── Dockerfile

├── day23\_main.py

├── requirements.txt

└── README.md

```



\## Machine Learning Model



Model: Gradient Boosting Regressor



Target: `net\_revenue`



| Evaluation metric | Result |

|---|---:|

| Training records | 4,000 |

| Test records | 1,000 |

| Input features | 12 |

| RMSE | 301.97 |

| MAE | 123.84 |

| R² | 0.9451 |



\## Docker Configuration



The Dockerfile:

\- Uses Python 3.13 slim.

\- Installs the application dependencies.

\- Copies the FastAPI application and trained model.

\- Runs the application as a non-root user.

\- Reads the hosting platform's `PORT` variable.

\- Defaults to port 8000 for local development.



\## Build the Docker Image



From the repository root:



```powershell

docker build -t retail-revenue-api:day23 .\\Day23-Cloud-Deployment

```



\## Run Locally with a Custom Port



```powershell

docker run -d --name retail-revenue-api-day23 -p 8080:8080 -e PORT=8080 retail-revenue-api:day23

```



\## API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | API information |

| GET | `/health` | Application health |

| GET | `/metadata` | Model information |

| POST | `/predict` | Revenue prediction |

| GET | `/docs` | Interactive Swagger documentation |



\## Local Container Verification



The following checks were completed successfully:



\- Container started and remained running.

\- Health endpoint returned `healthy`.

\- Model loaded successfully.

\- Metadata endpoint returned the expected model information.

\- Prediction endpoint returned a prediction.

\- Container listened on the configured port 8080.



Example health response:



```json

{

&#x20; "status": "healthy",

&#x20; "model\_loaded": true

}

```



\## Automated Testing



Run:



```powershell

python -m pytest ".\\Day23-Cloud-Deployment\\tests" -v

```



Result: \*\*15 passed, 1 warning\*\*.



The warning concerns the Starlette/httpx test-client deprecation and did not cause test failures.



\## Project Verification Pipeline



Run:



```powershell

python ".\\Day23-Cloud-Deployment\\day23\_main.py"

```



The pipeline verifies required project files and executes the API test suite.



\## Render Cloud Deployment Configuration



The project is prepared for deployment through Render using its Docker runtime.



Recommended service configuration:



\- Repository: `cybertraining07/Data-Skills-30-Day`

\- Branch: `master`

\- Root Directory: `Day23-Cloud-Deployment`

\- Runtime: Docker

\- Dockerfile Path: `Dockerfile`

\- Health Check Path: `/health`



Render supplies the `PORT` environment variable. The Dockerfile uses that value automatically.



\*\*Deployment status:\*\* Local Docker deployment verified. Public Render deployment must be completed and its live URL tested before claiming that the service is cloud-hosted.



\## Skills Demonstrated



\- Machine learning model deployment

\- REST API development

\- Docker containerization

\- Dynamic port configuration

\- Cloud deployment preparation

\- API health monitoring

\- Automated testing

\- Deployment documentation



