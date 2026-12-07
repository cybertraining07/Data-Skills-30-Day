\# Day 14 – Business Intelligence Dashboard



An interactive Business Intelligence (BI) dashboard built with Python, Pandas, Streamlit, and Plotly. This project transforms simulated sales transaction data into actionable business insights through interactive visualizations, KPI tracking, and automated Excel reporting.



\## Project Overview



The dashboard analyzes 3,000 sales transactions covering January 2025 to December 2026.



It provides insights into:

\- Revenue and profitability

\- Monthly and daily sales trends

\- Regional performance

\- Product and category performance

\- Customer segment performance

\- Sales channel performance



\## Technologies Used



\- Python 3.13

\- Pandas

\- Streamlit

\- Plotly

\- OpenPyXL

\- Pytest



\## Dataset



The generated dataset contains 3,000 transactions and 13 columns:



\- Order ID

\- Order Date

\- Region

\- Category

\- Product

\- Segment

\- Sales Channel

\- Payment Method

\- Quantity

\- Discount

\- Sales

\- Cost

\- Profit



The dataset is generated using a reproducible random seed.



\## Key Business Results



| KPI | Result |

|---|---:|

| Total Revenue | $2,904,212.27 |

| Total Profit | $1,086,534.95 |

| Total Orders | 3,000 |

| Total Quantity Sold | 16,560 |

| Average Order Value | $968.07 |

| Profit Margin | 37.41% |



\### Business Insights



\- South is the highest-performing region by revenue.

\- Technology is the leading category by revenue.

\- Laptop is the top product by revenue.

\- Overall profit margin is approximately 37.41%.



\## Dashboard Features



\- Interactive date-range filtering

\- Region, category, and customer-segment filters

\- Revenue, profit, order, and margin KPI cards

\- Monthly revenue and profit trends

\- Daily sales analysis

\- Regional performance comparisons

\- Category and product analysis

\- Customer segment analysis

\- Sales channel analysis

\- Automated business insights

\- Filtered transaction table

\- CSV data download



\## Excel Business Intelligence Report



The project automatically generates:



`outputs/Day14\_Business\_Intelligence\_Report.xlsx`



The workbook contains eight worksheets:



1\. Executive Summary

2\. Monthly Performance

3\. Regional Performance

4\. Category Performance

5\. Product Performance

6\. Customer Segments

7\. Sales Channels

8\. Transactions



It includes formatted KPI summaries, business insights, and Excel charts.



\## Project Structure



```text

Day14-Business-Intelligence-Dashboard/

│

├── data/

│   └── daily\_sales\_transactions.csv

│

├── outputs/

│   └── Day14\_Business\_Intelligence\_Report.xlsx

│

├── tests/

│   └── test\_day14.py

│

├── app.py

├── day14\_generate\_data.py

├── day14\_analysis.py

├── day14\_excel\_report.py

├── .gitignore

└── README.md

```



\## Installation



Clone the repository and navigate to the project directory.



Install dependencies:



```bash

pip install pandas streamlit plotly openpyxl pytest

```



\## Generate the Dataset



```bash

python day14\_generate\_data.py

```



\## Run the Dashboard



```bash

streamlit run app.py

```



Open the local URL provided by Streamlit, normally:



`http://localhost:8501`



\## Generate the Excel Report



```bash

python day14\_excel\_report.py

```



\## Run Automated Tests



```bash

python -m pytest tests/test\_day14.py -v

```



\### Test Results



\*\*45 automated tests passed.\*\*



The test suite validates:

\- Dataset structure and quality

\- KPI calculations

\- Performance analysis

\- Business insights

\- Excel workbook structure and charts

\- Transaction records



\## Learning Outcomes



Through this project, I practiced:



\- Building interactive business intelligence dashboards

\- Performing multidimensional sales analysis

\- Creating business KPIs

\- Developing automated Excel reports

\- Communicating analytical findings

\- Writing automated tests for data projects



\## Author



\*\*Mukaila Owowole\*\*



GitHub: \[@cybertraining07](https://github.com/cybertraining07)



Project: \[30-Day Data Skills Training](https://github.com/cybertraining07/Data-Skills-30-Day)

