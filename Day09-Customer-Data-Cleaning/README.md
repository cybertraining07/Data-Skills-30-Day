

\# Day 9 – Customer Data Cleaning and Quality Control



\## Project Overview



This project demonstrates a complete customer data cleaning and quality-control workflow using Python and Pandas.



It takes a synthetic customer dataset containing missing values, invalid records, duplicate customers, inconsistent formatting, and incorrect age values, then processes the data into clean and quarantined datasets.



\## Dataset



The original dataset contains:

\- 30 customer records

\- 8 columns

\- Customer IDs, names, emails, phone numbers, cities, provinces, countries, and ages



The dataset is synthetic and does not contain real customer information.



\## Data Quality Issues Identified



\- Missing phone numbers

\- Missing customer age

\- Invalid email address

\- Duplicate customer records

\- Inconsistent text capitalization and whitespace

\- Invalid ages, including negative and out-of-range values



\## Cleaning and Validation Process



1\. Standardized names and location fields.

2\. Removed unnecessary whitespace.

3\. Converted emails to lowercase.

4\. Normalized phone numbers.

5\. Identified and removed duplicate customer records.

6\. Quarantined invalid email records.

7\. Quarantined customers with missing or invalid ages.

8\. Generated a cleaning audit log.

9\. Validated the cleaned dataset with automated tests.

10\. Exported a formatted Excel quality-control report.



\## Project Results



| Metric | Result |

|---|---:|

| Original records | 30 |

| Cleaned records | 24 |

| Quarantined records | 4 |

| Duplicate records removed | 2 |

| Automated tests passed | 15 |



All original records are accounted for:



24 cleaned + 4 quarantined + 2 duplicates removed = 30 original records.



\## Excel Quality-Control Report



The generated workbook contains five worksheets:



1\. KPI Summary

2\. Cleaned Customers

3\. Quarantined Customers

4\. Cleaning Audit Log

5\. Data Quality Checks



\## Visualizations



The project generates:



\- `day09\_customer\_quality\_dashboard.png`

\- `day09\_customer\_city\_distribution.png`



The dashboard includes record processing metrics, cleaned-versus-quarantined proportions, customer distribution by city, and customer age distribution.



\## Project Files



\- `generate\_customer\_data.py` – Generates the synthetic dataset.

\- `day09\_data\_inspection.py` – Inspects the original data.

\- `day09\_cleaning\_pipeline.py` – Cleans and quarantines customer records.

\- `day09\_validate\_cleaned\_data.py` – Validates data quality.

\- `day09\_excel\_report.py` – Creates the Excel report.

\- `day09\_verify\_excel.py` – Verifies the Excel workbook.

\- `day09\_visualizations.py` – Generates charts and dashboard.

\- `test\_day09.py` – Automated quality-control tests.



\## Technologies



\- Python

\- Pandas

\- Matplotlib

\- OpenPyXL

\- Pytest

\- Excel

\- Git and GitHub



\## How to Run



Activate the project virtual environment and install dependencies if needed.



```bash

python generate\_customer\_data.py

python day09\_data\_inspection.py

python day09\_cleaning\_pipeline.py

python day09\_validate\_cleaned\_data.py

python day09\_excel\_report.py

python day09\_verify\_excel.py

python day09\_visualizations.py

python -m pytest test\_day09.py -v

```



\## Testing



The project includes 15 automated tests covering:



\- Record counts

\- Customer ID uniqueness

\- Email uniqueness and validity

\- Age validation

\- Name formatting

\- Phone number validation

\- Quarantine rules

\- Audit log generation

\- Excel report generation

\- Record reconciliation



Latest test result: \*\*15 passed\*\*.



\## Learning Outcomes



This project demonstrates practical skills in:



\- Data cleaning and preprocessing

\- Data validation

\- Duplicate detection

\- Missing-value handling

\- Data quarantine and audit logging

\- Excel reporting

\- Data visualization

\- Automated testing

\- Reproducible data workflows



