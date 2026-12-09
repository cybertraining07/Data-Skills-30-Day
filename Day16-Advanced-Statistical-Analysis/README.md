

\# Day 16 — Advanced Statistical Analysis



\## Project Overview



This project demonstrates an end-to-end business analytics workflow using Python. It generates a reproducible retail dataset, performs statistical analysis, investigates business relationships, detects outliers, creates visualizations, and exports a professional Excel report.



\## Objectives



\- Generate reproducible simulated retail transaction data.

\- Calculate descriptive statistics and business KPIs.

\- Estimate 95% confidence intervals.

\- Investigate relationships using Pearson correlation.

\- Conduct hypothesis tests using ANOVA, chi-square, and Welch's t-test.

\- Detect profit outliers using the Interquartile Range (IQR) method.

\- Compare regional, customer segment, and product category performance.

\- Generate six business visualizations.

\- Produce an Excel report with 11 worksheets.

\- Validate key calculations and data quality with automated tests.



\## Technology Stack



\- Python 3.13

\- Pandas

\- NumPy

\- SciPy

\- Matplotlib

\- Seaborn

\- OpenPyXL

\- Pytest



\## Project Structure



```text

Day16-Advanced-Statistical-Analysis/

│

├── data/

│   └── business\_performance\_day16.csv

│

├── outputs/

│   ├── descriptive\_statistics.csv

│   ├── confidence\_intervals.csv

│   ├── correlation\_analysis.csv

│   ├── hypothesis\_tests.csv

│   ├── profit\_outliers.csv

│   ├── region\_performance.csv

│   ├── customer\_segment\_performance.csv

│   ├── category\_performance.csv

│   ├── statistical\_analysis\_summary.json

│   └── Day16\_Advanced\_Statistical\_Analysis.xlsx

│

├── charts/

│   ├── monthly\_revenue\_profit\_trend.png

│   ├── average\_profit\_by\_segment.png

│   ├── delivery\_vs\_satisfaction.png

│   ├── correlation\_heatmap.png

│   ├── profit\_distribution\_outliers.png

│   └── return\_rate\_by\_region.png

│

├── tests/

│   └── test\_day16.py

│

├── day16\_generate\_data.py

├── day16\_analysis.py

├── day16\_visualizations.py

├── day16\_excel\_report.py

├── day16\_main.py

└── README.md

```



\## Dataset



The project generates 5,000 simulated retail transactions containing 17 columns.



The dataset includes:

\- Order information and dates

\- Regions and customer segments

\- Product categories and products

\- Units and unit prices

\- Discounts and marketing expenditure

\- Delivery time and customer satisfaction

\- Returns, revenue, costs, and profit



The generated dataset contains no missing values and uses a fixed random seed for reproducibility.



\## Business Results



| Metric | Result |

|---|---:|

| Transactions | 5,000 |

| Gross Revenue | $6,394,447.46 |

| Net Revenue | $5,591,357.85 |

| Total Profit | $1,385,139.40 |

| Average Profit per Order | $277.03 |

| Returned Orders | 223 |

| Return Rate | 4.46% |

| Missing Values | 0 |



\## Statistical Analysis



The analysis includes:



1\. Descriptive statistics

2\. 95% confidence intervals

3\. Pearson correlation analysis

4\. One-way ANOVA for customer segments

5\. Chi-square test for returns and region

6\. Welch's independent samples t-test for discount groups

7\. IQR-based profit outlier detection



\### Hypothesis Test Results



| Test | p-value | Result at 0.05 |

|---|---:|---|

| Delivery time vs satisfaction | 1.708246e-173 | Significant |

| Profit across customer segments | 0.6790131 | Not significant |

| Returns vs region | 0.2535027 | Not significant |

| High vs low discount profit | 7.850468e-24 | Significant |



Statistical significance indicates evidence against the relevant null hypothesis. It does not establish causation.



\## Visualizations



Six charts are generated:

\- Monthly revenue and profit trends

\- Average profit by customer segment

\- Delivery time versus customer satisfaction

\- Business metrics correlation heatmap

\- Profit distribution and outliers

\- Return rate by region



\## Excel Deliverable



The generated workbook is:



`outputs/Day16\_Advanced\_Statistical\_Analysis.xlsx`



It contains 11 worksheets:



1\. Executive Summary

2\. KPI Summary

3\. Descriptive Stats

4\. Confidence Intervals

5\. Correlations

6\. Hypothesis Tests

7\. Profit Outliers

8\. Regional Performance

9\. Segment Performance

10\. Category Performance

11\. Visualizations



\## Installation



Install the required dependencies:



```powershell

python -m pip install pandas numpy scipy matplotlib seaborn openpyxl pytest

```



\## Run the Complete Project



From the project directory:



```powershell

python day16\_main.py

```



The main runner generates the dataset, runs the statistical analysis, creates the visualizations, builds the Excel report, and executes the automated tests.



\## Run Tests Separately



```powershell

python -m pytest -v -o addopts=""

```



\## Test Results



All 10 automated tests passed during project validation.



Tests cover:

\- Dataset dimensions and data quality

\- Unique order identifiers

\- Reproducibility

\- Profit calculation

\- Returned-order revenue handling

\- Confidence interval calculations

\- Outlier detection

\- Dataset date range



\## Methodological Notes



This project uses simulated data for learning and portfolio demonstration.



The statistical tests rely on assumptions about the observations and test methods. The results should be interpreted with those assumptions in mind. Correlation does not establish causation, and multiple hypothesis tests can increase the risk of false-positive findings.



\## Author



Independent Data Analytics Project



GitHub: https://github.com/cybertraining07



\## Skills Demonstrated



Python, Pandas, NumPy, SciPy, Statistical Analysis, Hypothesis Testing, Confidence Intervals, Correlation Analysis, Outlier Detection, Data Visualization, Seaborn, Matplotlib, Excel Automation, OpenPyXL, Pytest, Business Intelligence, and Data Storytelling.



