\# Day 17 — Retail Profit Prediction Using Machine Learning



\## Project Overview



This project applies supervised machine learning techniques to predict retail business profit using historical transaction data.



The objective is to compare multiple regression algorithms, evaluate their predictive performance, identify influential business features, and present the findings through visualizations and an Excel report.



This is Day 17 of my 30-Day Data Skills Training portfolio.



\## Business Problem



Retail businesses need reliable estimates of expected profit to support planning, pricing, and operational decisions.



This project investigates the following question:



\*\*Can transaction and marketing-related information be used to predict retail profit?\*\*



The project compares four regression approaches and evaluates their performance using standard regression metrics.



\## Dataset



\- Source: Day 16 Advanced Statistical Analysis project.

\- File: `data/retail\_business\_data.csv`

\- Records: 5,000 transactions.

\- Columns: 17.

\- Missing values: 0.

\- Unique order IDs: 5,000.



The dataset is simulated business data. It is used for learning, experimentation, and portfolio demonstration; it does not represent verified real-world company transactions.



\### Main dataset fields



\- Order ID and order date

\- Region and customer segment

\- Product category and product

\- Units and unit price

\- Discount percentage

\- Marketing spend

\- Delivery days

\- Customer satisfaction score

\- Return status

\- Gross revenue, net revenue, cost, and profit



\## Prediction Target and Features



\*\*Target variable:\*\* `profit`



The model uses 11 input features, including transaction, product, marketing, and date-related information.



Date-based feature engineering extracts calendar information such as month, quarter, and day of the week.



\### Leakage prevention



To reduce target leakage, direct financial outcome fields such as gross revenue, net revenue, and cost are excluded from the model inputs.



Post-transaction fields such as delivery days, satisfaction score, and return status are also excluded from the prediction features.



The intention is to evaluate predictions using information that could reasonably be available before the final profit outcome is known.



\## Machine Learning Methodology



The project follows these steps:



1\. Load and inspect the dataset.

2\. Validate data quality and column types.

3\. Engineer date-related features.

4\. Separate the prediction target from input features.

5\. Preprocess numerical and categorical variables.

6\. Split the data into training and testing sets.

7\. Train and compare four regression models.

8\. Evaluate predictions using regression metrics.

9\. Examine feature importance.

10\. Generate visualizations and an Excel report.



\### Train/test split



\- Training records: 4,000 (80%)

\- Testing records: 1,000 (20%)



\### Models evaluated



1\. Dummy Baseline

2\. Linear Regression

3\. Random Forest Regressor

4\. Gradient Boosting Regressor



\### Evaluation metrics



\- \*\*MAE:\*\* Mean Absolute Error.

\- \*\*RMSE:\*\* Root Mean Squared Error.

\- \*\*R²:\*\* Coefficient of determination.



Lower MAE and RMSE indicate smaller prediction errors. A higher R² indicates that the model explains more variation in the target within the evaluation dataset.



\## Model Results



| Model | MAE | RMSE | R² |

|---|---:|---:|---:|

| Dummy Baseline | 278.19 | 436.19 | -0.0010 |

| Linear Regression | 155.89 | 333.85 | 0.4136 |

| Random Forest | 100.53 | 304.68 | 0.5116 |

| Gradient Boosting | 104.20 | 302.83 | 0.5175 |



\### Results interpretation



Gradient Boosting achieved the lowest RMSE and highest R² among the four evaluated models.



Random Forest achieved the lowest MAE.



The results show that the tree-based models performed better than the baseline and linear regression on this dataset. The difference between the best models also demonstrates why model selection should consider multiple evaluation metrics rather than relying on a single score.



\## Feature Importance



The feature-importance analysis identifies which input variables contributed most strongly to model performance.



The leading features included:



1\. Unit price

2\. Units

3\. Discount percentage

4\. Category

5\. Region



Some permutation-importance values may be negative. This is valid: it can mean that shuffling a feature slightly improved the evaluation score, suggesting that the feature did not provide useful predictive information in that evaluation.



Feature importance indicates predictive contribution, not causation.



\## Visualizations



The project generates five visualizations:



\- `model\_error\_comparison.png`

\- `model\_r2\_comparison.png`

\- `actual\_vs\_predicted\_profit.png`

\- `prediction\_residual\_distribution.png`

\- `top\_feature\_importance.png`



These charts compare model performance, examine prediction quality, and summarize feature importance.



\## Excel Report



Generated report:



`outputs/Day17\_Predictive\_Analytics\_Report.xlsx`



The workbook contains six worksheets:



1\. Executive Summary

2\. Model Comparison

3\. Feature Importance

4\. Test Predictions

5\. Prediction Error Analysis

6\. Visualizations



The workbook provides a structured presentation of the model results and supporting analysis.



\## Technologies Used



\- Python

\- Pandas

\- NumPy

\- Scikit-learn

\- Matplotlib

\- Seaborn

\- Joblib

\- OpenPyXL

\- Pytest

\- Excel

\- Git and GitHub



\## Project Structure



```text

Day17-Predictive-Analytics/

│

├── data/

│   └── retail\_business\_data.csv

│

├── outputs/

│   ├── best\_profit\_prediction\_model.joblib

│   ├── feature\_importance.csv

│   ├── model\_comparison.csv

│   ├── model\_summary.json

│   ├── test\_predictions.csv

│   └── Day17\_Predictive\_Analytics\_Report.xlsx

│

├── charts/

│   ├── model\_error\_comparison.png

│   ├── model\_r2\_comparison.png

│   ├── actual\_vs\_predicted\_profit.png

│   ├── prediction\_residual\_distribution.png

│   └── top\_feature\_importance.png

│

├── tests/

│   └── test\_day17.py

│

├── day17\_model.py

├── day17

