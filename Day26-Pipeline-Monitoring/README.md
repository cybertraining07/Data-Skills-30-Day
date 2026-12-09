

\# Day 26 — Data Pipeline Monitoring and Automation



\## Project Overview



A Python-based pipeline monitoring system that tracks ETL execution, records successful and failed runs, measures execution duration, stores monitoring history in SQLite, and generates operational reports.



This project integrates with the Day 25 Automated ETL Data Pipeline.



\## Technologies



\- Python 3.13

\- Pandas

\- SQLite

\- Pytest

\- Python Logging and Timing

\- PowerShell



\## Project Structure



```text

Day26-Pipeline-Monitoring/

├── data/

│   └── pipeline\_monitor.db

├── logs/

├── monitoring/

│   └── pipeline\_monitor.py

├── reports/

│   └── pipeline\_monitor\_report.txt

├── tests/

│   └── test\_pipeline\_monitor.py

├── run\_monitor.py

└── README.md

```



\## Monitoring Features



1\. Execute and monitor an ETL pipeline.

2\. Record successful and failed executions.

3\. Measure pipeline execution duration.

4\. Capture error messages when execution fails.

5\. Store execution history in SQLite.

6\. Calculate success and failure statistics.

7\. Generate monitoring reports.



\## Run the Monitoring System



From the repository root:



```powershell

python .\\Day26-Pipeline-Monitoring\\run\_monitor.py

```



\## Run Automated Tests



```powershell

python -m pytest .\\Day26-Pipeline-Monitoring\\tests\\test\_pipeline\_monitor.py -v

```



\## Verified Execution Results



| Metric | Result |

|---|---:|

| Pipeline status | SUCCESS |

| Extracted records | 20 |

| Processed records | 20 |

| Rejected records | 0 |

| Total revenue | 9,585.00 |

| Execution duration | 0.1034 seconds |

| Monitoring tests | 6 passed |



\## Failure Monitoring



The monitoring system was tested with a simulated pipeline failure.



It successfully:

\- Detected the exception.

\- Recorded the FAILED status.

\- Captured the error message.

\- Updated execution history and monitoring statistics.



\## Key Skills Demonstrated



\- ETL pipeline monitoring

\- Python automation

\- SQLite database management

\- Execution-time measurement

\- Exception handling

\- Failure tracking

\- Operational reporting

\- Automated testing with Pytest



