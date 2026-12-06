\# Day 8 – Advanced Pandas Sales Analysis



\## Project Overview



This project demonstrates advanced Python Pandas skills through the analysis of a synthetic business sales dataset containing 100 transactions across six products, four regions, five sales representatives, and three customer segments.



\## Project Objectives



\- Perform advanced data filtering using multiple conditions.

\- Group and aggregate sales data.

\- Analyze business performance using pivot tables.

\- Generate professional Excel reports.

\- Create business performance visualizations.

\- Validate project outputs using automated tests.



\## Technologies Used



\- Python 3.13

\- Pandas 3.1.2

\- Matplotlib 3.11.2

\- OpenPyXL

\- Pytest



\## Key Business Findings



| Metric | Result |

|---|---:|

| Total transactions | 100 |

| Total revenue | $167,705.50 |

| Average order value | $1,677.06 |

| Top product | Laptop |

| Top product revenue | $78,240.00 |

| Top region | Canada |

| Top regional revenue | $62,470.00 |

| Top sales representative | Edward |

| Top representative revenue | $47,540.75 |



\## Pandas Skills Demonstrated



1\. Advanced filtering with multiple conditions.

2\. Sorting and ranking using `sort\_values()` and `nlargest()`.

3\. Grouping with `groupby()`.

4\. Multiple aggregations using `agg()`.

5\. Pivot tables using `pd.pivot\_table()`.

6\. Reshaping with `unstack()`.

7\. Excel export using `ExcelWriter`.

8\. Business visualization using Matplotlib.



\## Excel Report



The generated workbook contains seven worksheets:



1\. KPI Summary

2\. Raw Sales Data

3\. Product Analysis

4\. Region Analysis

5\. Sales Rep Analysis

6\. Segment Analysis

7\. Product Region Pivot



\## Visualizations



\- Product revenue chart

\- Regional revenue chart

\- Sales representative performance chart

\- Overall business performance dashboard



\## Automated Testing



The project includes 13 automated tests using Pytest.



\*\*Test result: 13 passed.\*\*



\## How to Run



Install dependencies if necessary:



```bash

python -m pip install pandas matplotlib openpyxl pytest

```



Generate the dataset:



```bash

python generate\_day08\_data.py

```



Run the analysis:



```bash

python day08\_data\_inspection.py

python day08\_advanced\_filtering.py

python day08\_groupby\_analysis.py

python day08\_pivot\_tables.py

```



Generate reports and visualizations:



```bash

python day08\_excel\_report.py

python day08\_visualizations.py

```



Run automated tests:



```bash

python -m pytest test\_day08.py -v

```



\## Project Outputs



\- `day08\_sales\_data.csv`

\- `day08\_advanced\_sales\_report.xlsx`

\- `day08\_product\_revenue.png`

\- `day08\_region\_revenue.png`

\- `day08\_sales\_rep\_revenue.png`

\- `day08\_business\_dashboard.png`



\## Data Disclaimer



The sales dataset is synthetically generated for educational and portfolio demonstration purposes. It does not represent actual customer transactions.



\## Skills Demonstrated



Python, Pandas, Data Analysis, Data Cleaning, Business Intelligence, Excel Reporting, Data Visualization, Pivot Tables, Statistical Analysis, and Automated Testing.

