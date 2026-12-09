

\# Day 24 — Data Cleaning \& Validation Assistant



\## Project Overview



A Python-based data quality assistant that analyzes customer datasets, detects data-quality problems, and generates auditable reports.



The project demonstrates practical data validation, error detection, automated testing, and reporting using Python and pandas.



\## Objectives



\- Detect missing values and duplicate records.

\- Identify invalid data types and out-of-range values.

\- Validate email addresses and dates.

\- Detect negative financial and transaction values.

\- Generate structured CSV issue reports.

\- Produce business-readable data-quality summaries.

\- Verify functionality through automated tests.



\## Technology Stack



\- Python 3.13

\- pandas

\- NumPy

\- pytest



\## Project Structure



```text

Day24-Data-Cleaning-Validation/

├── data/

│   └── raw\_customer\_data.csv

├── outputs/

│   └── data\_quality\_issues.csv

├── reports/

│   ├── day24\_report.py

│   └── Day24\_Data\_Quality\_Summary.txt

├── tests/

│   └── test\_day24.py

├── day24\_main.py

└── README.md

```



\## Validation Results



The sample dataset contains 13 customer records and 7 columns.



| Quality issue | Detected |

|---|---:|

| Missing values | 2 |

| Negative values | 2 |

| Duplicate records | 1 |

| Out-of-range values | 1 |

| Invalid data types | 1 |

| Invalid dates | 1 |

| \*\*Total issues\*\* | \*\*8\*\* |



\## Generated Outputs



\### 1. CSV Issue Report



`outputs/data\_quality\_issues.csv`



Contains the row index, customer ID, affected column, issue type, original value, and explanation.



\### 2. Data Quality Summary



`reports/Day24\_Data\_Quality\_Summary.txt`



Provides a business-readable overview of the dataset and detected issues.



\## Automated Testing



Run the tests from the repository root:



```powershell

python -m pytest ".\\Day24-Data-Cleaning-Validation\\tests\\test\_day24.py" -v

```



\*\*Verified result:\*\* 12 tests passed.



\## Run the Assistant



From the repository root:



```powershell

python ".\\Day24-Data-Cleaning-Validation\\day24\_main.py"

```



Generate the summary report:



```powershell

python ".\\Day24-Data-Cleaning-Validation\\reports\\day24\_report.py"

```



\## Key Skills Demonstrated



\- Data cleaning and validation

\- Data-quality auditing

\- pandas data processing

\- Duplicate and missing-value detection

\- Data type and range validation

\- Automated testing with pytest

\- CSV and text report generation

\- Reproducible Python project organization



\## Project Outcome



Successfully developed a reusable data-quality validation assistant that detected 8 issues in a sample customer dataset, generated two report outputs, and passed 12 automated tests.



\---



\*\*30-Day Data Skills Training — Day 24 of 30\*\*



