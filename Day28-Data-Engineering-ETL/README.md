\# Day 28 — Data Engineering and ETL Pipeline Development



\## Project Overview



This project implements an end-to-end Extract, Transform, Load (ETL) pipeline using Python, Pandas, and SQLite. It processes raw sales transaction data, identifies invalid records, removes duplicates, calculates business metrics, and loads validated records into a SQLite data warehouse.



The project also generates a multi-sheet Excel business intelligence report and includes automated tests to verify data quality and pipeline outputs.



\## Architecture



```text

Raw Sales CSV

&#x20;    |

&#x20;    v

&#x20; Extraction

&#x20;    |

&#x20;    v

&#x20; Transformation

&#x20; - Remove duplicate IDs

&#x20; - Validate numeric values

&#x20; - Validate dates

&#x20; - Identify incomplete records

&#x20; - Calculate revenue and profit

&#x20;    |

&#x20;    +------> Rejected Records CSV

&#x20;    |

&#x20;    v

&#x20; Cleaned Sales Data

&#x20;    |

&#x20;    +------> Cleaned CSV

&#x20;    |

&#x20;    +------> SQLite Data Warehouse

&#x20;                   |

&#x20;                   v

&#x20;            Excel Business Report

```



\## Technology Stack



\- Python 3.13

\- Pandas

\- SQLite

\- OpenPyXL

\- Pytest

\- PowerShell



\## Project Structure



```text

Day28-Data-Engineering-ETL/

├── data/

│   ├── raw\_sales\_data.csv

│   ├── cleaned\_sales\_data.csv

│   └── rejected\_sales\_data.csv

├── database/

│   └── sales\_warehouse.db

├── logs/

│   └── etl\_pipeline.log

├── reports/

│   └── Day28\_ETL\_Business\_Report.xlsx

├── src/

│   ├── etl\_pipeline.py

│   └── generate\_report.py

├── tests/

│   └── test\_etl\_pipeline.py

└── README.md

```



\## ETL Pipeline Results



| Metric | Result |

|---|---:|

| Extracted records | 41 |

| Cleaned records | 36 |

| Rejected records | 4 |

| Duplicate transaction IDs removed | 1 |

| Total revenue | $16,060.00 |

| Total profit | $5,580.00 |



\## Data Quality Checks



The pipeline checks for:



\- Duplicate transaction IDs.

\- Missing required values.

\- Invalid dates.

\- Non-positive quantities.

\- Invalid unit prices.

\- Negative costs.

\- Costs greater than selling prices.



Invalid records are separated into a rejected-records CSV for auditing.



\## Excel Business Intelligence Report



The generated Excel report contains seven worksheets:



1\. Executive Summary

2\. Regional Performance

3\. Category Performance

4\. Monthly Performance

5\. Customer Performance

6\. Rejected Records

7\. Pipeline Metrics



\## How to Run



From the repository root:



```powershell

python .\\Day28-Data-Engineering-ETL\\src\\etl\_pipeline.py

```



Generate the Excel report:



```powershell

python .\\Day28-Data-Engineering-ETL\\src\\generate\_report.py

```



Run automated tests:



```powershell

python -m pytest .\\Day28-Data-Engineering-ETL\\tests\\test\_etl\_pipeline.py -v

```



\## Automated Testing



\*\*16 automated tests passed.\*\*



The tests verify:



\- Raw dataset structure.

\- Cleaned and rejected record counts.

\- Data quality.

\- Revenue and profit calculations.

\- SQLite database records and revenue.

\- Excel report generation and worksheet count.



\## Key Skills Demonstrated



\- ETL pipeline development

\- Data extraction and transformation

\- Data cleaning and validation

\- Duplicate detection

\- Exception and rejected-record handling

\- SQLite database integration

\- Business metric calculations

\- Excel reporting and analytics

\- Automated testing with Pytest

\- Reproducible data engineering workflows



\## Author



GitHub: \[cybertraining07](https://github.com/cybertraining07)

