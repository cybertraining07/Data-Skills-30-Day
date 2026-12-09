\# Day 29 — Pipeline Orchestration and Monitoring



\## Project Overview



This project demonstrates an automated data pipeline with extraction, transformation, loading (ETL), execution tracking, and monitoring capabilities.



It processes sales transaction data, validates records, calculates business metrics, stores cleaned data in SQLite, and generates an HTML dashboard for pipeline monitoring.



\## Objectives



\- Build a reusable ETL pipeline.

\- Validate and transform raw sales data.

\- Separate cleaned and rejected records.

\- Load processed data into a SQLite database.

\- Record pipeline execution history.

\- Track successful and failed executions.

\- Generate an HTML monitoring dashboard.

\- Implement automated tests with pytest.



\## Technologies



\- Python 3.13

\- Pandas

\- SQLite

\- HTML and CSS

\- Pytest

\- Git and GitHub



\## Project Structure



```text

Day29-Pipeline-Orchestration-Monitoring/

├── data/

│   ├── pipeline\_sales\_data.csv

│   ├── processed\_sales\_data.csv

│   └── rejected\_sales\_data.csv

├── database/

│   └── pipeline\_warehouse.db

├── logs/

│   └── pipeline\_orchestrator.log

├── reports/

│   ├── latest\_run\_summary.json

│   ├── pipeline\_run\_history.csv

│   └── pipeline\_monitoring\_dashboard.html

├── src/

│   ├── pipeline\_orchestrator.py

│   └── monitoring\_dashboard.py

├── tests/

│   └── test\_pipeline\_monitoring.py

└── README.md

```



\## Pipeline Architecture



1\. \*\*Extract:\*\* Read and validate the raw sales dataset.

2\. \*\*Transform:\*\* Convert data types, identify invalid records, remove duplicates, and calculate revenue and profit.

3\. \*\*Load:\*\* Store cleaned transactions in SQLite and export cleaned and rejected CSV files.

4\. \*\*Monitor:\*\* Record execution status, duration, and business metrics.

5\. \*\*Visualize:\*\* Generate an HTML dashboard displaying pipeline performance.



\## Dataset and Results



| Metric | Result |

|---|---:|

| Raw records | 20 |

| Cleaned records | 20 |

| Rejected records | 0 |

| Total revenue | $10,620.00 |

| Total profit | $3,961.00 |

| Successful pipeline runs | 2 |

| Failed pipeline runs | 0 |

| Pipeline success rate | 100% |



\## Monitoring Dashboard



The dashboard displays:



\- Total pipeline executions

\- Successful and failed runs

\- Pipeline success rate

\- Average execution time

\- Latest execution status

\- Revenue and profit metrics

\- Execution history



The dashboard is generated as:



`reports/pipeline\_monitoring\_dashboard.html`



\## Automated Testing



The project includes 21 automated tests covering:



\- Dataset structure and validation

\- Data cleaning and integrity

\- Revenue and profit calculations

\- Pipeline execution summary

\- Execution history

\- SQLite database records

\- Dashboard content

\- Log file generation



\*\*Test result: 21 passed in 0.54 seconds.\*\*



Run the tests from the repository root:



```powershell

python -m pytest .\\Day29-Pipeline-Orchestration-Monitoring\\tests\\test\_pipeline\_monitoring.py -v

```



\## Run the Pipeline



From the repository root:



```powershell

python .\\Day29-Pipeline-Orchestration-Monitoring\\src\\pipeline\_orchestrator.py

```



Generate the monitoring dashboard:



```powershell

python .\\Day29-Pipeline-Orchestration-Monitoring\\src\\monitoring\_dashboard.py

```



\## Key Skills Demonstrated



\- Data engineering and ETL development

\- Python automation

\- Data validation and quality control

\- SQL and SQLite database management

\- Pipeline orchestration

\- Execution monitoring and logging

\- Business metrics and reporting

\- Automated testing

\- Technical documentation



\## Project Outcome



Successfully developed and tested an end-to-end data pipeline with execution tracking and an HTML monitoring dashboard. The implementation demonstrates practical data engineering, automation, data quality, and monitoring skills.

