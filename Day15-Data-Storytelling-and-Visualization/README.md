

\# Day 15 — Data Storytelling and Visualization



\## Project Overview



This project transforms 5,000 simulated retail transactions into actionable business insights through data analysis, visualization, and executive reporting.



The goal is to demonstrate how Python-based data analytics can communicate business performance, identify trends, explain revenue and profitability patterns, and support data-driven decision-making.



The project includes a complete analytics workflow, from dataset generation and exploratory analysis to interactive visualizations, an HTML executive report, and a multi-sheet Excel business performance report.



\## Project Objectives



\- Generate and validate a realistic retail transaction dataset.

\- Analyze revenue, profit, customer segments, products, regions, and discounts.

\- Calculate executive-level business KPIs.

\- Identify business trends and performance patterns.

\- Create professional static and interactive visualizations.

\- Generate an executive storytelling report in HTML.

\- Produce a formatted Excel report with charts and detailed analysis.

\- Implement automated tests to validate data quality and reporting outputs.



\## Dataset Description



The project uses a simulated retail sales dataset containing:



| Attribute | Description |

|---|---|

| Records | 5,000 transactions |

| Columns | 15 |

| Date range | January 2024 – December 2026 |

| Regions | 5 |

| Product categories | 4 |

| Customer segments | 3 |

| Sales channels | Multiple |



\### Dataset Columns



\- Order\_ID

\- Order\_Date

\- Year

\- Month

\- Region

\- Category

\- Product

\- Segment

\- Sales\_Channel

\- Quantity

\- Unit\_Price

\- Discount

\- Sales

\- Cost

\- Profit



The dataset was generated using Python with a fixed random seed to ensure reproducibility.



\## Technologies and Libraries



\- Python 3.13

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Plotly

\- OpenPyXL

\- Pytest



\## Key Business KPIs



| KPI | Result |

|---|---:|

| Total Revenue | $8,153,088.43 |

| Total Profit | $3,116,089.84 |

| Total Orders | 5,000 |

| Total Quantity Sold | 27,445 |

| Average Order Value | $1,630.62 |

| Overall Profit Margin | 38.22% |

| Average Discount | 10.61% |



\## Key Business Findings



\### 1. Revenue Performance



The business generated approximately $8.15 million in revenue and $3.12 million in profit over the three-year reporting period.



Revenue changed by approximately 0.73% between 2025 and 2026, indicating relatively flat recent annual performance.



\### 2. Regional Performance



The South region generated the highest revenue:



\- South: approximately $1.85 million

\- West: approximately $1.79 million

\- North: approximately $1.71 million

\- East: approximately $1.50 million

\- Central: approximately $1.30 million



\### 3. Product Category Performance



Technology was the leading product category, contributing approximately 71.2% of total revenue.



This highlights the importance of technology products to the business's overall revenue.



\### 4. Product Performance



The Tablet category product generated the highest revenue among individual products, at approximately $1.49 million.



\### 5. Customer Segments



The Consumer segment generated the largest share of revenue:



\- Consumer: approximately 47.32%

\- Corporate: approximately 32.42%

\- Small Business: approximately 20.25%



\### 6. Discount Analysis



The 5% discount group recorded the highest observed profit margin at approximately 38.60%.



This is an observational finding and does not establish that a 5% discount causes higher profitability.



\## Visualizations



The project generates seven visualizations:



1\. Yearly Revenue Performance

2\. Monthly Revenue and Profit Trends

3\. Regional Revenue Comparison

4\. Category Revenue Share

5\. Customer Segment Revenue

6\. Discount and Profit Margin Analysis

7\. Interactive Revenue Trend



Static visualizations are saved as PNG files, while the interactive revenue trend is saved as an HTML file.



\## Executive Reports



\### HTML Executive Storytelling Report



`reports/Day15\_Executive\_Storytelling\_Report.html`



Includes:

\- Executive KPIs

\- Business insights

\- Revenue and profitability analysis

\- Regional and category comparisons

\- Product and customer segment performance

\- Discount analysis

\- Visualizations

\- Strategic recommendations

\- Methodology and analytical limitations



\### Excel Business Performance Report



`reports/Day15\_Business\_Performance\_Report.xlsx`



Contains nine worksheets:



1\. Executive Summary

2\. Yearly Performance

3\. Monthly Performance

4\. Regional Performance

5\. Category Performance

6\. Product Performance

7\. Customer Segments

8\. Discount Analysis

9\. Transactions



The workbook includes seven charts, formatted analysis tables, executive KPIs, and all 5,000 transaction records.



\## Project Structure



```text

Day15-Data-Storytelling-and-Visualization/

│

├── data/

│   └── retail\_business\_performance.csv

│

├── charts/

│   ├── yearly\_revenue.png

│   ├── monthly\_revenue\_profit.png

│   ├── regional\_revenue.png

│   ├── category\_revenue\_share.png

│   ├── customer\_segment\_revenue.png

│   ├── discount\_profit\_margin.png

│   └── interactive\_revenue\_trend.html

│

├── reports/

│   ├── Day15\_Executive\_Storytelling\_Report.html

│   └── Day15\_Business\_Performance\_Report.xlsx

│

├── tests/

│   └── test\_day15.py

│

├── day15\_generate\_data.py

├── day15\_analysis.py

├── day15\_visualizations.py

├── day15\_storytelling\_report.py

├── day15\_excel\_report.py

├── .gitignore

└── README.md

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/cybertraining07/Data-Skills-30-Day.git

```



Navigate to the project:



```bash

cd Data-Skills-30-Day/Day15-Data-Storytelling-and-Visualization

```



Install the dependencies:



```bash

pip install pandas numpy matplotlib seaborn plotly openpyxl pytest

```



\## Running the Project



\### 1. Generate the dataset



```bash

python day15\_generate\_data.py

```



\### 2. Run business analysis



```bash

python day15\_analysis.py

```



\### 3. Generate visualizations



```bash

python day15\_visualizations.py

```



\### 4. Generate the HTML executive report



```bash

python day15\_storytelling\_report.py

```



\### 5. Generate the Excel business report



```bash

python day15\_excel\_report.py

```



\### 6. Run automated tests



```bash

python -m pytest tests/test\_day15.py -v

```



\## Automated Testing



The project includes 26 automated tests covering:



\- Dataset existence and structure

\- Dataset record and column counts

\- Required columns

\- Missing values and duplicate IDs

\- Positive sales and profit values

\- Dataset date range

\- KPI calculation accuracy

\- Revenue reconciliation across business dimensions

\- Visualization file generation

\- HTML report content

\- Excel workbook structure

\- Excel chart count

\- Transaction record count



\*\*Latest test result: 26 passed in 1.66 seconds.\*\*



\## Business Recommendations



Based on the observed results:



1\. Investigate opportunities to improve revenue growth following the relatively flat 2026 performance.

2\. Maintain strong inventory and availability for high-performing Technology products.

3\. Examine the strategies contributing to the South region's revenue leadership.

4\. Develop targeted campaigns for Corporate and Small Business customers.

5\. Continue monitoring discount levels and their relationship with profitability.



These recommendations are exploratory and should be validated with additional operational and customer data before implementation.



\## Analytical Limitations



\- The dataset is simulated and does not represent actual company transactions.

\- Observed associations do not establish causation.

\- The analysis does not include inventory costs, customer acquisition costs, or external market conditions.

\- Business recommendations should be validated against real-world data.



\## Skills Demonstrated



\- Data generation and validation

\- Data cleaning and preparation

\- Exploratory data analysis

\- Business intelligence

\- KPI development

\- Revenue and profitability analysis

\- Customer segmentation

\- Data visualization

\- Interactive reporting

\- Excel report automation

\- Python programming

\- Automated testing

\- Business storytelling and insight communication



\## Author



\*\*Mukaila Owowole\*\*



GitHub: \[@cybertraining07](https://github.com/cybertraining07)



Project: \[Data Skills 30-Day Training](https://github.com/cybertraining07/Data-Skills-30-Day)



