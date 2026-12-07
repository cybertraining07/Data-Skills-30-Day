\# Day 13 — Time Series Analysis and Sales Forecasting



\## Project Overview



This project develops an end-to-end sales forecasting system using Python, Pandas, NumPy, Matplotlib, Seaborn, Statsmodels, and Scikit-learn.



It analyzes two years of simulated e-commerce sales data, identifies trends and seasonal patterns, compares three forecasting models, and generates business-ready visualizations and an Excel report.



\## Project Objectives



\- Generate 730 days of simulated daily sales data.

\- Analyze revenue trends and weekly seasonality.

\- Calculate 7-day, 30-day, and 90-day moving averages.

\- Perform time-series decomposition.

\- Build and evaluate three forecasting models.

\- Compare forecasting accuracy using MAE, RMSE, and MAPE.

\- Generate four visualizations.

\- Produce an eight-sheet Excel business report.

\- Validate the project with automated tests.



\## Dataset



The dataset contains 730 daily records from January 1, 2024, to December 30, 2025.



| Feature | Description |

|---|---|

| date | Daily transaction date |

| revenue | Daily sales revenue |

| orders | Number of orders |

| units\_sold | Total units sold |

| average\_order\_value | Average revenue per order |

| day\_of\_week | Day of the week |

| month | Calendar month |

| year | Calendar year |

| is\_weekend | Weekend indicator |

| marketing\_campaign | Marketing campaign indicator |



The data is simulated for educational and analytical purposes.



\## Key Technologies



\- Python 3.13

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Statsmodels

\- Scikit-learn

\- OpenPyXL

\- Pytest



\## Analysis and Methodology



\### 1. Exploratory Time-Series Analysis



\- Revenue trend analysis.

\- Moving averages (7, 30, and 90 days).

\- Rolling standard deviation.

\- Daily revenue changes and percentage changes.

\- Weekday and monthly revenue comparisons.

\- Weekly seasonal decomposition.



\### 2. Forecasting Models



Three models were evaluated:



1\. \*\*Naive Forecast:\*\* Uses the last training observation as the forecast.

2\. \*\*Moving Average:\*\* Uses the average of the last seven training observations.

3\. \*\*Exponential Smoothing:\*\* Uses additive trend and weekly seasonality with Holt-Winters exponential smoothing.



The dataset was split chronologically:



\- Training: 584 observations (80%).

\- Testing: 146 observations (20%).



No future test observations were used to train the models.



\### 3. Model Evaluation



Forecast performance was measured using:



\- \*\*MAE:\*\* Mean Absolute Error.

\- \*\*RMSE:\*\* Root Mean Squared Error.

\- \*\*MAPE:\*\* Mean Absolute Percentage Error.



\### Forecast Results



| Model | MAE | RMSE | MAPE |

|---|---:|---:|---:|

| Exponential Smoothing | $1,361.67 | $1,648.11 | 20.34% |

| Moving Average | $1,300.39 | $1,844.87 | 17.97% |

| Naive | $1,352.62 | $1,845.20 | 19.18% |



\*\*Model observations:\*\*



\- Exponential Smoothing achieved the lowest RMSE.

\- Moving Average achieved the lowest MAE and MAPE.

\- Model selection depends on which forecasting error metric matters most to the business.



\## Business Insights



The simulated dataset produced the following results:



| Metric | Result |

|---|---:|

| Total Revenue | $4,635,984.81 |

| Average Daily Revenue | $6,350.66 |

| Total Orders | 61,832 |

| Total Units Sold | 95,655 |

| Highest Daily Revenue | $16,155.29 |

| Lowest Daily Revenue | $3,187.96 |



\### Key Findings



\*\*1. Weekend Performance\*\*



\- Average weekend revenue: $7,971.34.

\- Average weekday revenue: $5,704.88.



Weekend revenue was substantially higher than weekday revenue.



\*\*2. Marketing Campaign Performance\*\*



\- Campaign-day average revenue: $11,065.49.

\- Non-campaign average revenue: $6,148.60.



Campaign days showed higher average revenue in the simulated dataset. This comparison does not establish that campaigns caused the increase.



\*\*3. Weekly Seasonality\*\*



Saturday recorded the highest average daily revenue, while Wednesday recorded the lowest.



\*\*4. Monthly Patterns\*\*



March and December showed relatively high average monthly revenue.



\## Visualizations



Four visualizations are generated:



1\. Daily revenue and moving averages.

2\. Time-series decomposition.

3\. Actual versus forecasted revenue.

4\. Forecasting model performance comparison.



\## Excel Business Report



The generated workbook is:



`outputs/Day13\_Sales\_Forecasting\_Report.xlsx`



It contains eight worksheets:



1\. Executive Summary

2\. Daily Sales

3\. Time Series Analysis

4\. Sales Summary

5\. Weekday Analysis

6\. Monthly Analysis

7\. Model Comparison

8\. Forecast Results



The Model Comparison worksheet includes an Excel chart.



\## Project Structure



```text

Day13-Time-Series-Forecasting/

│

├── data/

│   └── daily\_sales.csv

│

├── outputs/

│   ├── time\_series\_analysis.csv

│   ├── sales\_summary.csv

│   ├── weekday\_analysis.csv

│   ├── monthly\_analysis.csv

│   ├── decomposition.csv

│   ├── forecast\_model\_comparison.csv

│   ├── sales\_forecasts.csv

│   ├── revenue\_trend.png

│   ├── time\_series\_decomposition.png

│   ├── actual\_vs\_forecast.png

│   ├── model\_performance.png

│   └── Day13\_Sales\_Forecasting\_Report.xlsx

│

├── tests/

│   └── test\_day13.py

│

├── day13\_generate\_data.py

├── day13\_analysis.py

├── day13\_forecasting.py

├── day13\_visualizations.py

├── day13\_excel\_report.py

├── day13\_main.py

├── README.md

└── .gitignore

```



\## Installation and Usage



Clone the repository:



```bash

git clone https://github.com/cybertraining07/Data-Skills-30-Day.git

```



Navigate to the project:



```bash

cd Data-Skills-30-Day/Day13-Time-Series-Forecasting

```



Install dependencies:



```bash

pip install pandas numpy matplotlib seaborn statsmodels scikit-learn openpyxl pytest

```



Run the complete pipeline:



```bash

python day13\_main.py

```



Run automated tests:



```bash

python -m pytest tests/test\_day13.py -v

```



\## Testing



The project includes 21 automated tests covering:



\- Dataset structure and integrity.

\- Missing values and date ordering.

\- Revenue, orders, and units sold.

\- Time-series analysis outputs.

\- Moving averages

