
# Day 11 – Customer Cohort Analysis

## Project Overview

This project performs customer cohort analysis using Python and Pandas.

It analyzes customer purchasing behavior, groups customers by their first purchase month, calculates monthly retention rates, and generates visualizations and an Excel business intelligence report.

## Business Objectives

- Understand customer retention over time.
- Identify monthly customer cohorts.
- Measure repeat purchasing behavior.
- Analyze revenue by product category.
- Present findings in an executive-friendly Excel report.

## Dataset

The project uses synthetically generated e-commerce data.

| Dataset | Records |
|---|---:|
| Customers | 1,000 |
| Transactions | 3,081 |
| Unique purchasing customers | 1,000 |

Date range: January 5, 2025 – December 31, 2025.

Total revenue: $1,310,266.90

Average order value: $425.27

## Technical Skills

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- Pytest
- Customer cohort analysis
- Data visualization
- Excel reporting
- Automated testing

## Project Structure

```text
Day11-Customer-Cohort-Analysis/
│
├── data/
│   ├── customers.csv
│   └── transactions.csv
│
├── outputs/
│   ├── cohort_transactions.csv
│   ├── cohort_table.csv
│   ├── retention_matrix.csv
│   ├── cohort_summary.csv
│   ├── retention_heatmap.png
│   ├── retention_trends.png
│   ├── cohort_sizes.png
│   ├── revenue_by_category.png
│   └── Day11_Customer_Cohort_Report.xlsx
│
├── tests/
│   └── test_day11.py
│
├── day11_generate_data.py
├── day11_cohort.py
├── day11_visualizations.py
├── day11_excel_report.py
├── day11_main.py
└── README.md
```

## Key Analysis

### Cohort Analysis

Customers are grouped according to the month of their first purchase.

### Retention Analysis

Monthly retention is calculated by comparing the number of returning customers with the original cohort size.

### Revenue Analysis

Revenue is analyzed across product categories and monthly periods.

## Visualizations

The project generates:

1. Customer retention heatmap.
2. Customer retention trends.
3. Cohort size comparison.
4. Revenue by product category.

## Excel Report

The generated Excel workbook contains five worksheets:

1. Executive Summary
2. Cohort Retention
3. Cohort Customers
4. Revenue Analysis
5. Monthly Trends

## Testing

Automated tests are implemented using Pytest.

Run the tests:

```powershell
python -m pytest tests/test_day11.py -v
```

Latest test result:

**11 passed in 0.82 seconds.**

## How to Run

Activate the project virtual environment from the parent repository:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install pandas numpy matplotlib seaborn openpyxl pytest
```

Run the data generator:

```powershell
python day11_generate_data.py
```

Run cohort analysis:

```powershell
python day11_cohort.py
```

Generate visualizations:

```powershell
python day11_visualizations.py
```

Generate the Excel report:

```powershell
python day11_excel_report.py
```

Run automated tests:

```powershell
python -m pytest tests/test_day11.py -v
```

## Project Status

Completed – Day 11 of the 30-Day Data Skills Training Series.

All 11 automated tests passed.
