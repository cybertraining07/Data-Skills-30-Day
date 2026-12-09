

\# Day 20 — Ensemble Learning



\## Project Overview



This project evaluates eight regression algorithms to predict

retail transaction net revenue.



The objective is to compare traditional regression, tree-based

models, boosting algorithms, and ensemble techniques using a

consistent training and evaluation process.



\## Dataset



\- Records: 5,000

\- Original columns: 17

\- Engineered columns: 4

\- Total columns after feature engineering: 21

\- Missing values: 0

\- Duplicate records: 0

\- Target variable: `net\_revenue`



\## Feature Engineering



Four date-based features were created:



\- `order\_month`

\- `order\_quarter`

\- `order\_weekday`

\- `order\_year`



The model uses 12 input features:



\- 8 numerical features

\- 4 categorical features



Potential target leakage variables and identifiers were excluded,

including gross revenue, cost, profit, delivery days, and

satisfaction score.



\## Models Evaluated



Eight models were trained and compared:



1\. Ridge Regression

2\. Random Forest

3\. Extra Trees

4\. Voting Regressor

5\. Bagging Regressor

6\. AdaBoost Regressor

7\. Gradient Boosting

8\. HistGradientBoosting



\## Methodology



\- Train/test split: 80/20

\- Training records: 4,000

\- Testing records: 1,000

\- Cross-validation: 5-fold

\- Random state: 42

\- Numerical preprocessing: median imputation and standardization

\- Categorical preprocessing: most-frequent imputation and one-hot encoding



Evaluation metrics:



\- Root Mean Squared Error (RMSE)

\- Mean Absolute Error (MAE)

\- R-squared (R²)



\## Model Performance



| Model | Test RMSE | Test MAE | Test R² |

|---|---:|---:|---:|

| Gradient Boosting | 301.97 | 123.84 | 0.9451 |

| Random Forest | 308.25 | 116.19 | 0.9428 |

| Voting Regressor | 309.52 | 117.84 | 0.9423 |

| HistGradientBoosting | 312.02 | 118.55 | 0.9414 |

| Extra Trees | 343.52 | 127.45 | 0.9289 |

| Bagging Regressor | 381.18 | 185.64 | 0.9125 |

| AdaBoost Regressor | 537.66 | 360.86 | 0.8259 |

| Ridge Regression | 664.23 | 449.29 | 0.7343 |



\## Best Model



Gradient Boosting achieved the lowest test RMSE:



\- RMSE: 301.97

\- MAE: 123.84

\- R²: 0.9451



Random Forest achieved the lowest MAE at 116.19.



This demonstrates that the best model can differ depending on

the evaluation metric.



Compared with the Day 19 optimized Random Forest RMSE of 307.13,

the Day 20 Gradient Boosting model achieved approximately 1.68%

lower RMSE on the reported test results.



\## Feature Importance



The Gradient Boosting model identified units and unit price as

its two most influential features.



Their combined feature importance was approximately 99.04%.



Feature importance describes model reliance, not causal

relationships.



\## Project Outputs



\### Charts



\- `charts/ensemble\_rmse\_comparison.png`

\- `charts/ensemble\_mae\_comparison.png`

\- `charts/ensemble\_r2\_comparison.png`

\- `charts/gradient\_boosting\_feature\_importance.png`



\### Reports



\- `outputs/Day20\_Ensemble\_Learning\_Report.xlsx`

\- `outputs/ensemble\_model\_comparison.csv`

\- `outputs/ensemble\_summary.json`

\- `outputs/gradient\_boosting\_feature\_importance.csv`



\### Models



\- `outputs/best\_ensemble\_model.joblib`

\- `outputs/all\_ensemble\_models.joblib`



\## Automated Testing



The project includes 26 automated tests covering:



\- Dataset integrity

\- Feature engineering

\- Target leakage prevention

\- Model definitions

\- Training outputs

\- Evaluation metrics

\- Visualizations

\- Excel report generation



All 26 tests passed.



\## Run the Project



From the repository root:



```powershell

python ".\\Day20-Ensemble-Learning\\day20\_main.py"

```



This runs model training, visualization generation, Excel report

generation, and automated testing.



\## Technologies



\- Python

\- pandas

\- NumPy

\- scikit-learn

\- Matplotlib

\- Seaborn

\- Joblib

\- OpenPyXL

\- pytest



\## Key Learning Outcomes



\- Ensemble learning and model comparison

\- Bagging and boosting

\- Voting regression

\- Cross-validation

\- Feature importance analysis

\- Regression performance evaluation

\- Automated machine learning pipeline development

\- Excel reporting and data visualization



\---



\*\*Day 20 of 30 — Data Skills Training Project\*\*



