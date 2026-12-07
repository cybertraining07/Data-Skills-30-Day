

\# Day 12: A/B Testing and Statistical Analysis



\## Project Overview



This project demonstrates how to evaluate an A/B experiment using Python, statistical hypothesis testing, data visualization, and automated Excel reporting.



The objective is to determine whether a redesigned website experience (Treatment Group B) produces a statistically significant improvement in purchase conversion compared with the existing experience (Control Group A).



\*\*Dataset:\*\* 10,000 simulated website visitors  

\*\*Experiment Groups:\*\* 5,000 visitors per group



\## Business Scenario



An e-commerce company wants to test whether a redesigned website experience improves customer purchasing behaviour.



\- \*\*Group A:\*\* Existing website experience (Control)

\- \*\*Group B:\*\* Redesigned website experience (Treatment)



Each visitor is assigned to one group, and the experiment records whether the visitor makes a purchase.



\## Key Results



| Metric | Control A | Treatment B |

|---|---:|---:|

| Visitors | 5,000 | 5,000 |

| Purchases | 493 | 559 |

| Conversion Rate | 9.86% | 11.18% |



\### Experiment Findings



\- Absolute conversion lift: \*\*1.32 percentage points\*\*

\- Relative conversion lift: \*\*13.39%\*\*

\- Additional purchases observed: \*\*66\*\*

\- Z-score: \*\*2.1512\*\*

\- P-value: \*\*0.031463\*\*

\- 95% confidence interval: \*\*0.1176% to 2.5224%\*\*



\### Statistical Conclusion



At the 5% significance level, the p-value is below 0.05. Therefore, the null hypothesis is rejected.



The simulated experiment provides statistically significant evidence of a higher conversion rate in Treatment Group B.



\## Statistical Methods



1\. Conversion rate calculation

2\. Two-sided two-proportion z-test

3\. Pooled standard error under the null hypothesis

4\. 95% confidence interval for the difference in conversion rates

5\. Absolute and relative conversion lift

6\. Estimated additional purchases



The confidence interval uses an approximate unpooled Wald method.



\## Visualizations



The project generates four visualizations:



1\. Conversion rate comparison

2\. Purchase distribution

3\. Confidence interval

4\. Statistical significance



All charts are saved in the `outputs/` directory.



\## Visual Results



\### Conversion Rate Comparison



!\[Conversion Rate Comparison](outputs/conversion\_rate\_comparison.png)



\### Purchase Distribution



!\[Purchase Distribution](outputs/purchase\_distribution.png)



\### Confidence Interval



!\[Confidence Interval](outputs/confidence\_interval.png)



\### Statistical Significance



!\[Statistical Significance](outputs/statistical\_significance.png)



\## Excel Report



The generated Excel workbook is:



`outputs/Day12\_AB\_Testing\_Report.xlsx`



It contains five worksheets:



1\. Executive Summary

2\. Conversion Analysis

3\. Statistical Results

4\. Business Impact

5\. Experiment Data



The workbook includes an embedded chart and all 10,000 experiment records.



\## Technologies Used



\- Python 3

\- Pandas

\- NumPy

\- SciPy

\- Matplotlib

\- Seaborn

\- OpenPyXL

\- Pytest



\## Project Structure



```text

Day12-AB-Testing-Analysis/

│

├── data/

│   └── ab\_test\_data.csv

│

├── outputs/

│   ├── ab\_test\_results.csv

│   ├── conversion\_rate\_comparison.png

│   ├── purchase\_distribution.png

│   ├── confidence\_interval.png

│   ├── statistical\_significance.png

│   └── Day12\_AB\_Testing\_Report.xlsx

│

├── tests/

│   └── test\_day12.py

│

├── day12\_generate\_data.py

├── day12\_analysis.py

├── day12\_visualizations.py

├── day12\_excel\_report.py

├── day12\_main.py

├── README.md

└── .gitignore

```



\## Installation



Install the required Python packages:



```bash

pip install pandas numpy scipy matplotlib seaborn openpyxl pytest

```



\## How to Run



Run the complete analysis pipeline:



```bash

python day12\_main.py

```



Run the automated tests:



```bash

python -m pytest tests/test\_day12.py -v

```



\## Testing



The project includes 16 automated tests covering:



\- Dataset size and required columns

\- Unique visitor identifiers

\- Equal experiment group sizes

\- Binary purchase outcomes

\- Conversion rate calculations

\- Statistical significance

\- Confidence interval

\- Business impact calculations

\- Generated output files

\- Excel workbook structure and embedded chart



\*\*Latest test result: 16 passed.\*\*



\## Important Limitations



\- The dataset is simulated and does not represent actual customer behaviour.

\- Statistical conclusions depend on assumptions such as random assignment and independent visitor outcomes.

\- The confidence interval is an approximate method.

\- Results from this exercise should not be presented as evidence of a real-world business outcome.



\## Learning Outcomes



This project demonstrates practical skills in:



\- A/B testing

\- Statistical hypothesis testing

\- Conversion rate optimization

\- Business impact analysis

\- Data visualization

\- Excel report automation

\- Python testing

\- Data analysis and reporting

\- Project organization and documentation



\---



\*\*Day 12 of the 30-Day Data Skills Training Series\*\*



