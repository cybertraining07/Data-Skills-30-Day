\# Day 30 Capstone: Customer Churn Prediction \& Business Intelligence



\## Project Overview



This capstone project develops an end-to-end customer churn analytics and machine learning solution using Python, Pandas, Scikit-learn, and Streamlit.



The project combines data engineering, exploratory data analysis, predictive modeling, model interpretation, automated testing, and interactive business intelligence into one integrated workflow.



The objective is to identify customer churn patterns, estimate customer churn risk, and provide actionable business recommendations to support customer retention.



\*\*Dataset:\*\* 5,000 synthetic customer records  

\*\*Problem Type:\*\* Binary Classification  

\*\*Selected Model:\*\* Logistic Regression  

\*\*Dashboard:\*\* Streamlit



\---



\## Business Objectives



\- Analyze customer retention and churn patterns.

\- Identify customer characteristics associated with churn.

\- Compare machine learning classification models.

\- Evaluate predictive performance using classification metrics.

\- Estimate customer churn probability.

\- Quantify monthly revenue associated with churned customers.

\- Communicate insights through an interactive dashboard.



\---



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming |

| Pandas | Data manipulation and analysis |

| NumPy | Numerical computation |

| Scikit-learn | Machine learning and preprocessing |

| Matplotlib | Data visualization |

| Seaborn | Statistical visualization |

| Plotly | Interactive charts |

| Streamlit | Interactive dashboard |

| Joblib | Model serialization |

| Pytest | Automated testing |

| CSV | Dataset and analytical outputs |



\---



\## Project Structure



```text

Day30-Capstone-Data-Analytics-ML/

│

├── data/

│   └── customer\_churn.csv

│

├── src/

│   ├── generate\_dataset.py

│   ├── exploratory\_analysis.py

│   ├── train\_model.py

│   ├── model\_interpretation.py

│   └── dashboard.py

│

├── models/

│   └── best\_customer\_churn\_model.joblib

│

├── reports/

│   ├── model\_comparison.csv

│   ├── classification\_report.json

│   ├── feature\_importance.csv

│   ├── feature\_importance.png

│   ├── confusion\_matrix.png

│   ├── churn\_distribution.png

│   ├── churn\_by\_contract.png

│   ├── churn\_by\_internet\_service.png

│   ├── monthly\_charges\_distribution.png

│   └── churn\_by\_tenure.png

│

└── tests/

&#x20;   └── test\_day30.py

```



\---



\## Dataset Overview



The project uses a reproducible synthetic customer dataset containing 5,000 records and 12 columns.



Key features include:



\- Customer age

\- Customer tenure

\- Contract type

\- Internet service

\- Payment method

\- Support tickets

\- Monthly charges

\- Total charges

\- Paperless billing

\- Dependents

\- Customer churn status



\### Data Quality



| Metric | Result |

|---|---:|

| Total records | 5,000 |

| Total columns | 12 |

| Missing values | 0 |

| Duplicate customer IDs | 0 |

| Minimum total charges | $15.48 |



\---



\## Exploratory Data Analysis



\### Business Performance



| KPI | Result |

|---|---:|

| Total customers | 5,000 |

| Churned customers | 2,291 |

| Retained customers | 2,709 |

| Churn rate | 45.82% |

| Retention rate | 54.18% |

| Average monthly charges | $68.32 |

| Monthly revenue at risk | $160,151.53 |



\### Churn by Contract Type



| Contract | Churn Rate |

|---|---:|

| Month-to-month | 59.47% |

| One year | 40.57% |

| Two year | 14.43% |



\### Churn by Internet Service



| Service | Churn Rate |

|---|---:|

| DSL | 42.69% |

| Fiber optic | 49.60% |

| No internet | 41.57% |



\### Key Business Insights



1\. Month-to-month customers have the highest observed churn rate.

2\. Two-year contract customers have substantially lower observed churn.

3\. Fiber optic customers have the highest churn rate among the internet service categories.

4\. Monthly revenue associated with churned customers represents an important retention opportunity.

5\. Customer support activity and tenure are useful variables to investigate when assessing churn risk.



These are patterns in synthetic data, not evidence of real customer behavior or causal relationships.



\---



\## Machine Learning Development



Two classification algorithms were trained and evaluated:



1\. Logistic Regression

2\. Random Forest



\### Model Evaluation



The dataset was divided into:



\- Training set: 4,000 customers (80%)

\- Testing set: 1,000 customers (20%)



The split used stratification and a fixed random seed for reproducibility.



Preprocessing included:



\- Numerical missing-value imputation.

\- Numerical feature scaling.

\- Categorical missing-value imputation.

\- One-hot encoding.

\- Exclusion of customer IDs from model features.



\### Model Comparison



| Metric | Logistic Regression | Random Forest |

|---|---:|---:|

| Accuracy | 64.80% | 64.30% |

| Precision | 59.53% | 59.81% |

| Recall | 72.27% | 67.25% |

| F1-score | 65.29% | 63.31% |

| ROC-AUC | 70.72% | 70.52% |



\*\*Selected model: Logistic Regression\*\*



Logistic Regression achieved the highest ROC-AUC of 0.7072 and was selected as the final model.



Its churn-class recall was approximately 72%, meaning it identified around 72% of actual churned customers in the test set.



\---



\## Model Interpretation



The Logistic Regression coefficients were analyzed to identify features associated with higher or lower predicted churn.



Important predictors included:



\- Month-to-month contract.

\- Two-year contract.

\- Electronic check payment.

\- Customer support tickets.

\- Customer tenure.

\- Dependents.



Positive coefficients increase the model's predicted churn odds, while negative coefficients decrease them, holding other model features constant.



These coefficients indicate model associations, not causation.



\---



\## Interactive Streamlit Dashboard



The dashboard provides:



\- Executive KPI monitoring.

\- Customer churn and retention analysis.

\- Contract-based churn visualization.

\- Internet service churn analysis.

\- Customer tenure analysis.

\- Machine learning model comparison.

\- Feature coefficient visualization.

\- Individual customer churn probability estimation.

\- Business retention recommendations.



\### Run the Dashboard



From the repository root:



```powershell

streamlit run .\\Day30-Capstone-Data-Analytics-ML\\src\\dashboard.py

```



\---



\## Automated Testing



The project includes 28 automated tests using Pytest.



Test coverage includes:



\- Dataset dimensions and quality.

\- Missing values and duplicate records.

\- Customer data validation.

\- Churn target validation.

\- Model artifact loading.

\- Model prediction outputs.

\- Prediction probability validation.

\- Model comparison reports.

\- Feature importance reports.

\- Visualization generation.

\- Dashboard availability.



\*\*Latest test result: 28 passed in 1.27 seconds.\*\*



Run tests:



```powershell

python -m pytest .\\Day30-Capstone-Data-Analytics-ML\\tests\\test\_day30.py -v

```



\---



\## Reproducibility



Run the project scripts from the repository root in this order:



```powershell

python .\\Day30-Capstone-Data-Analytics-ML\\src\\generate\_dataset.py



python .\\Day30-Capstone-Data-Analytics-ML\\src\\exploratory\_analysis.py



python .\\Day30-Capstone-Data-Analytics-ML\\src\\train\_model.py



python .\\Day30-Capstone-Data-Analytics-ML\\src\\model\_interpretation.py



python -m pytest .\\Day30-Capstone-Data-Analytics-ML\\tests\\test\_day30.py -v



streamlit run .\\Day30-Capstone-Data-Analytics-ML\\src\\dashboard.py

```



\---



\## Limitations



\- The dataset is synthetic and does not represent actual customers.

\- Model performance on synthetic data does not establish real-world predictive performance.

\- Revenue at risk is an estimate based on monthly charges of customers labeled as churned.

\- Model coefficients represent associations rather than causal effects.

\- Predictions should not be used as the sole basis for real customer decisions.



\---



\## Project Outcome



This capstone demonstrates an end-to-end data analytics and machine learning workflow, including:



\- Synthetic data generation.

\- Data quality validation.

\- Exploratory data analysis.

\- Business KPI development.

\- Machine learning model training.

\- Model evaluation and interpretation.

\- Interactive business intelligence.

\- Individual prediction workflows.

\- Automated software testing.



\*\*Day 30 of the 30-Day Data Skills Training Portfolio.\*\*

