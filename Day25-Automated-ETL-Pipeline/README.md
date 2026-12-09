

\# Day 25 — Automated ETL Data Pipeline



\## Project Overview



A Python-based automated ETL (Extract, Transform, Load) pipeline that processes retail sales data, validates records, calculates revenue, and stores processed data in CSV and SQLite formats.



\## Technologies



\- Python 3.13

\- Pandas

\- SQLite

\- Pytest

\- Logging



\## Project Structure



```text

Day25-Automated-ETL-Pipeline/

├── data/

│   ├── raw/

│   │   └── retail\_sales.csv

│   └── processed/

│       └── processed\_sales.csv

├── database/

│   └── retail\_sales.db

├── logs/

│   └── etl\_pipeline.log

├── reports/

│   └── etl\_summary.txt

├── tests/

│   └── test\_etl\_pipeline.py

├── etl\_pipeline.py

└── README.md

```



\## ETL Workflow



1\. \*\*Extract:\*\* Read raw retail sales records from CSV.

2\. \*\*Transform:\*\* Normalize text, validate numeric values, parse dates, remove duplicates and invalid records.

3\. \*\*Enrich:\*\* Calculate total revenue using quantity multiplied by unit price.

4\. \*\*Load:\*\* Save processed records to CSV and SQLite.

5\. \*\*Report:\*\* Generate an execution summary and maintain pipeline logs.



\## Execution



From the repository root:



```powershell

python .\\Day25-Automated-ETL-Pipeline\\etl\_pipeline.py

```



\## Test Execution



```powershell

python -m pytest .\\Day25-Automated-ETL-Pipeline\\tests\\test\_etl\_pipeline.py -v

```



\## Verified Results



| Metric | Result |

|---|---:|

| Extracted records | 20 |

| Processed records | 20 |

| Rejected records | 0 |

| Total revenue | 9,585.00 |

| Automated tests | 8 passed |



CSV and SQLite outputs were independently verified to contain 20 records and matching revenue totals.



\## Outputs



\- `data/processed/processed\_sales.csv`

\- `database/retail\_sales.db`

\- `reports/etl\_summary.txt`

\- `logs/etl\_pipeline.log`



\## Key Skills Demonstrated



\- Automated ETL pipeline development

\- Data cleaning and validation

\- Pandas data processing

\- SQL and SQLite integration

\- Data quality testing

\- Logging and execution reporting

\- Automated testing with Pytest



