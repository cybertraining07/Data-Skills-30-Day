

\# Day 19 — Model Optimization and Hyperparameter Tuning



\## Project Overview



This project develops and evaluates machine learning regression models to predict transaction-level net revenue using a retail business dataset.



The main objective is to establish baseline model performance, optimize model hyperparameters, compare results, and identify the best-performing model using consistent evaluation metrics.



\## Dataset



\- Records: 5,000 transactions

\- Original columns: 17

\- Missing values: 0

\- Duplicate rows: 0

\- Date range: January 1, 2024 – December 31, 2026

\- Prediction target: `net\_revenue`



\### Feature Engineering



Date features were extracted from `order\_date`:



\- `order\_month`

\- `order\_quarter`

\- `order\_weekday`

\- `order\_year`



The final model uses 12 input features:



\*\*Numerical features\*\*

\- units

\- unit\_price

\- discount\_pct

\- marketing\_spend

\- order\_month

\- order\_quarter

\- order\_weekday

\- order\_year



\*\*Categorical features\*\*

\- region

\- customer\_segment

\- category

\- product



Leakage-prone columns and transaction identifiers were excluded from model inputs, including gross revenue, cost, profit, delivery days, satisfaction score, return status, and order ID.



\## Machine Learning Models



Three baseline regression models were evaluated:



1\. Ridge Regression

2\. Random Forest Regressor

3\. Extra Trees Regressor



Hyperparameter optimization was performed on:



\- Random Forest using RandomizedSearchCV

\- Extra Trees using GridSearchCV



The baseline experiment used an 80/20 train-test split and five-fold cross-validation.



The hyperparameter searches used three-fold cross-validation on the training data. The held-out test set was retained for final evaluation.



\## Model Performance



| Model | Test RMSE | Test MAE | Test R² |

|---|---:|---:|---:|

| Optimized Random Forest | 307.13 | 113.99 | 0.9432 |

| Random Forest | 308.25 | 116.19 | 0.9428 |

| Extra Trees | 343.52 | 127.45 | 0.9289 |

| Optimized Extra Trees | 345.57 | 120.57 | 0.9281 |

| Ridge Regression | 664.23 | 449.29 | 0.7343 |



\### Best Model



\*\*Optimized Random Forest\*\*



Best hyperparameters:



\- `n\_estimators`: 207

\- `max\_depth`: 15

\- `max\_features`: 1.0

\- `min\_samples\_leaf`: 2

\- `min\_samples\_split`: 4

\- `bootstrap`: True



Final test metrics:



\- RMSE: 307.13

\- MAE: 113.99

\- R²: 0.9432



Compared with the baseline Random Forest, optimization improved:



\- Test RMSE by approximately 0.36%

\- Test MAE by approximately 1.89%



The improvement was modest, demonstrating that hyperparameter tuning does not necessarily produce large performance gains.



\## Visualizations



Four visualizations were generated:



1\. Model RMSE comparison

2\. Model MAE comparison

3\. Model R² comparison

4\. Random Forest baseline versus optimized performance



Charts are available in the `charts/` directory.



\## Excel Report



The generated workbook is:



`outputs/Day19\_Model\_Optimization\_Report.xlsx`



It contains eight worksheets:



1\. Executive Summary

2\. Baseline Models

3\. Optimized Models

4\. All Model Comparison

5\. Random Forest Parameters

6\. Extra Trees Parameters

7\. Methodology

8\. Visualizations



\## Project Structure



```text

Day19-Model-Optimization/

│

├── data/

│   └── retail\_business\_data.csv

│

├── outputs/

│   ├── baseline\_model\_comparison.csv

│   ├── baseline\_summary.json

│   ├── best\_baseline\_model.joblib

│   ├── hyperparameter\_tuning\_results.csv

│   ├── all\_model\_comparison.csv

│   ├── hyperparameter\_summary.json

│   ├── best\_optimized\_model.joblib

│   └── Day19\_Model\_Optimization\_Report.xlsx

│

├── charts/

│   ├── model\_mae\_comparison.png

│   ├── model\_r2\_comparison.png

│   ├── model\_rmse\_comparison.png

│   └── random\_forest\_optimization\_comparison.png

│

├── tests/

│   └── test\_day19.py

│

├── day19\_model\_optimization.py

├── day19\_hyperparameter\_tuning.py

├── day19\_visualizations.py

├── day19\_excel\_report.py

├── day19\_main.py

└── README.md

```



\## Technologies Used



\- Python

\- pandas

\- NumPy

\- scikit-learn

\- Matplotlib

\- Seaborn

\- Joblib

\- openpyxl

\- pytest



\## Running the Project



Install the required packages:



```bash

pip install pandas numpy scikit-learn matplotlib seaborn joblib openpyxl pytest

```



Run the complete pipeline from the project directory:



```bash

python day19\_main.py

```



Run the automated tests:



```bash

python -m pytest tests/test\_day19.py -v

```



\## Testing



The project includes 22 automated tests covering:



\- Dataset integrity

\- Feature engineering

\- Target and leakage validation

\- Preprocessing

\- Baseline model outputs

\- Hyperparameter optimization outputs

\- Model artifacts

\- Evaluation metrics

\- Visualizations

\- Excel report generation



\*\*Latest test result: 22 passed.\*\*



\## Important Methodological Limitation



This project predicts transaction-level net revenue using transaction attributes. It is not a time-series forecasting model for future business revenue.



Because net revenue is closely related to units, unit price, and discount, the model's performance should be interpreted in the context of those available transaction features. Performance on future periods, unseen products, or different business environments requires separate validation.



\## Key Learning Outcomes



\- Building regression pipelines with numerical and categorical preprocessing

\- Establishing baseline machine learning performance

\- Applying RandomizedSearchCV and GridSearchCV

\- Evaluating models with RMSE, MAE, and R²

\- Comparing optimized and baseline models

\- Saving reusable model artifacts

\- Automating project execution

\- Generating Excel reports and model visualizations

\- Validating machine learning workflows with pytest



\---



\*\*Project:\*\* 30 Days of Data Skills — Day 19  

\*\*Focus:\*\* Model Optimization and Hyperparameter Tuning



