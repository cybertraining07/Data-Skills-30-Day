

\# Day 27 – Advanced SQL Analytics and Business Intelligence



\## Project Overview



This project demonstrates advanced SQL analytics and business intelligence using a retail transaction dataset.



The objective is to transform raw retail transaction data into actionable business insights using SQLite, Python, pandas, and Excel.



The project includes database development, advanced SQL queries, business performance analysis, automated testing, and Excel reporting.



\## Technologies Used



\- Python 3.13

\- SQLite

\- SQL

\- pandas

\- openpyxl

\- pytest

\- Microsoft Excel



\## Project Structure



```text

Day27-Advanced-SQL-Analytics/

├── data/

│   └── retail\_transactions.csv

├── database/

│   ├── load\_data.py

│   ├── run\_analytics.py

│   ├── export\_report.py

│   └── retail\_analytics.db

├── reports/

│   └── Day27\_Advanced\_SQL\_Analytics\_Report.xlsx

├── sql/

│   └── advanced\_queries.sql

└── tests/

&#x20;   └── test\_day27.py

```



\## Dataset



The retail dataset contains:



\- 30 transactions

\- 20 unique customers

\- 9 data columns

\- 4 geographical regions

\- 3 product categories

\- 12 distinct products

\- Transaction dates from January to March 2026



\## SQL Analytics Implemented



Ten analytical queries were developed:



1\. Overall business performance

2\. Revenue and profit by region

3\. Category performance

4\. Monthly business performance

5\. Top customers using Common Table Expressions (CTEs)

6\. Product revenue ranking using RANK()

7\. Regional revenue ranking using DENSE\_RANK()

8\. Customer lifetime value and average transaction value

9\. Product-level profitability analysis

10\. Cumulative monthly revenue using window functions



\## Business Intelligence Results



| KPI | Result |

|---|---:|

| Total Transactions | 30 |

| Unique Customers | 20 |

| Units Sold | 77 |

| Total Revenue | $13,475 |

| Total Profit | $4,720 |

| Profit Margin | 35.03% |



\### Key Business Insights



\- Ontario generated the highest regional revenue at $7,440.

\- Electronics was the leading category, generating $7,860.

\- Laptop was the highest-revenue product at $3,400.

\- Mouse achieved the highest product profit margin at 60%.

\- Customer C101 had the highest lifetime spending at $2,550.

\- Monthly revenue declined from January through March.



\## Excel Business Intelligence Report



The automated Excel report contains 10 worksheets:



1\. Business Overview

2\. Regional Performance

3\. Category Performance

4\. Monthly Performance

5\. Top Customers

6\. Product Rankings

7\. Regional Rankings

8\. Customer Analytics

9\. Product Profitability

10\. Revenue Trends



\## How to Run the Project



Run these commands from the repository root.



\### 1. Load the dataset into SQLite



```powershell

python ".\\Day27-Advanced-SQL-Analytics\\database\\load\_data.py"

```



\### 2. Execute SQL analytics



```powershell

python ".\\Day27-Advanced-SQL-Analytics\\database\\run\_analytics.py"

```



\### 3. Export the Excel report



```powershell

python ".\\Day27-Advanced-SQL-Analytics\\database\\export\_report.py"

```



\### 4. Run automated tests



```powershell

pytest ".\\Day27-Advanced-SQL-Analytics\\tests\\test\_day27.py" -v

```



\## Quality Assurance



All 12 automated tests passed.



The tests validate:



\- Dataset structure and integrity

\- Missing values and transaction uniqueness

\- SQLite record count

\- Revenue and profit calculations

\- Regional and category coverage

\- SQL query count

\- Excel worksheet count

\- Monthly revenue reconciliation



\## Skills Demonstrated



\- Advanced SQL querying

\- Common Table Expressions (CTEs)

\- SQL window functions

\- Data aggregation and ranking

\- Relational database management

\- Python and pandas integration

\- Business intelligence reporting

\- Excel report automation

\- Data validation and automated testing



\## Project Status



\*\*Completed – Day 27 of the 30-Day Data Skills Training Project.\*\*



