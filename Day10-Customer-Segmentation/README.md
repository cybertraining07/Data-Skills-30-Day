

\# Day 10 — Customer Segmentation and Exploratory Data Analysis



\## Project Overview



This project analyzes customer transaction data using Python and Pandas. It combines exploratory data analysis (EDA), customer segmentation using RFM analysis, data visualization, and Excel reporting.



The objective is to identify valuable customer groups, understand purchasing behavior, and generate actionable business insights.



\## Dataset



\- 500 customer transactions

\- 100 unique customers

\- 6 product categories

\- 4 payment methods

\- Transaction dates from January 2025 to December 2026

\- Total revenue: $381,025.24



The dataset is synthetically generated for educational and portfolio purposes.



\## Tools and Technologies



\- Python 3.13

\- Pandas

\- NumPy

\- Matplotlib

\- OpenPyXL

\- Pytest



\## Project Tasks



\### 1. Exploratory Data Analysis



\- Dataset inspection and validation

\- Missing-value and duplicate checks

\- Descriptive statistics

\- Revenue by product category

\- Payment method distribution

\- Monthly revenue analysis



\### 2. RFM Customer Segmentation



Customer behavior is evaluated using:



\- Recency: Days since the customer's most recent purchase

\- Frequency: Number of transactions

\- Monetary: Total customer spending



Customers are assigned RFM scores from 1 to 4 and grouped into behavioral segments.



Segments include:



\- Champions

\- Loyal Customers

\- Potential Loyalists

\- At Risk

\- Hibernating



These are rule-based training segments, not predictions from a machine-learning model.



\### 3. Data Visualization



Generated visualizations include:



\- Customer segment distribution

\- Revenue by customer segment

\- Recency versus monetary value

\- Customer frequency distribution

\- Segment revenue chart



\### 4. Excel Reporting



The generated workbook contains five worksheets:



1\. Executive Summary

2\. Customer RFM

3\. Segment Summary

4\. Product Categories

5\. Monthly Revenue



The workbook includes formatted headers, filters, and frozen header rows.



\## Key Business Insights



\- Total customer revenue was $381,025.24.

\- Champions represented 26 customers.

\- Champions generated approximately 41.6% of total revenue.

\- Home \& Kitchen generated the highest product-category revenue.

\- Electronics generated the lowest product-category revenue.

\- The RFM analysis identifies customers who may benefit from retention and re-engagement campaigns.



\## Project Files



| File | Description |

|---|---|

| generate\_customer\_data.py | Generates the synthetic transaction dataset |

| day10\_eda.py | Exploratory data analysis |

| day10\_rfm\_analysis.py | RFM segmentation |

| day10\_visualizations.py | Generates charts and dashboard |

| day10\_excel\_report.py | Creates the Excel workbook |

| day10\_verify\_excel.py | Verifies Excel formatting and structure |

| test\_day10.py | Automated project tests |

| customer\_transactions.csv | Generated transaction dataset |

| day10\_customer\_rfm\_segments.csv | Customer RFM results |

| day10\_customer\_segmentation\_dashboard.png | Visualization dashboard |

| day10\_segment\_revenue.png | Segment revenue chart |

| day10\_customer\_segmentation\_report.xlsx | Excel report |



\## Testing



Run the automated tests:



```powershell

python -m pytest test\_day10.py -v

```



Result:



\*\*22 tests passed.\*\*



\## Skills Demonstrated



\- Python programming

\- Pandas data manipulation

\- Exploratory data analysis

\- Customer analytics

\- RFM segmentation

\- Business KPI analysis

\- Data visualization

\- Excel automation

\- Automated testing with Pytest

\- Data quality validation



\## Disclaimer



This project uses synthetic customer data. It is intended for educational and portfolio demonstration purposes.



