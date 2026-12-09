

\# Day 18 — Advanced Unsupervised Machine Learning



\## Project: Retail Transaction Segmentation



\### Overview



This project applies unsupervised machine learning techniques to a retail transaction dataset containing 5,000 records and 17 original columns.



The objective is to identify transaction patterns, compare clustering algorithms, evaluate cluster quality, and translate model outputs into business-oriented insights.



\### Objectives



\- Engineer and scale clustering features.

\- Apply K-Means clustering.

\- Perform hierarchical clustering.

\- Experiment with DBSCAN parameter combinations.

\- Evaluate models using Silhouette Score and Davies-Bouldin Index.

\- Use PCA to visualize high-dimensional clustering results.

\- Profile clusters using business performance indicators.

\- Generate visualizations and a multi-sheet Excel report.

\- Validate the pipeline with automated tests.



\### Dataset



| Attribute | Value |

|---|---:|

| Transactions | 5,000 |

| Original columns | 17 |

| Engineered features | 18 |

| Missing values | 0 |



The clustering features include transaction quantities, unit prices, discounts, marketing spend, categorical attributes, and date-derived features.



Identifiers and post-transaction outcome fields are excluded from clustering inputs. Business outcomes are used for post-hoc cluster profiling.



\### Algorithms and Results



\#### 1. K-Means



The experiment evaluated cluster counts from 2 to 8.



\- Selected cluster count: 4

\- Silhouette score: 0.1762

\- Davies-Bouldin Index: 2.1313



K-Means produced four interpretable transaction groups based on the engineered input features.



\#### 2. Hierarchical Clustering



Ward linkage was evaluated across cluster counts from 2 to 8.



\- Best silhouette cluster count: 8

\- Silhouette score: 0.1516

\- Davies-Bouldin Index: 1.8512



\#### 3. DBSCAN



Twelve parameter combinations were tested using four epsilon values and three minimum-sample settings.



Best silhouette experiment:



\- Epsilon: 2.0965

\- Minimum samples: 15

\- Detected clusters: 44

\- Noise observations: 13.38%

\- Silhouette score: 0.3002

\- Davies-Bouldin Index: 1.3408



DBSCAN achieved the highest reported silhouette score, but generated many small clusters and a substantial noise group. Its result should therefore not automatically be considered the most useful business segmentation.



\### PCA Visualization



The first two principal components explain approximately 24.01% of the variance:



\- PC1: 13.04%

\- PC2: 10.97%



The two-dimensional projection is used for visualization, not as a complete representation of the original feature space.



\### Business Analysis



The K-Means clusters were profiled using:



\- Average transaction quantity

\- Average unit price

\- Discount percentage

\- Marketing spend

\- Gross and net revenue

\- Cost and profit

\- Delivery time

\- Satisfaction score

\- Return rate



These are transaction-level clusters, not confirmed customer segments.



\### Visualizations



The `charts/` directory contains:



\- `kmeans\_cluster\_sizes.png`

\- `kmeans\_pca\_clusters.png`

\- `dbscan\_cluster\_distribution.png`

\- `dbscan\_pca\_clusters.png`



\### Excel Report



The generated workbook is:



`outputs/Day18\_Unsupervised\_Machine\_Learning\_Report.xlsx`



It contains ten worksheets:



1\. Executive Summary

2\. KMeans Comparison

3\. Hierarchical

4\. DBSCAN Experiments

5\. Business Profiles

6\. Categorical Profiles

7\. KMeans Assignments

8\. DBSCAN Assignments

9\. PCA Projection

10\. Methodology



\### Project Structure



```text

Day18-Unsupervised-Machine-Learning/

│

├── data/

├── outputs/

├── charts/

├── tests/

├── day18\_clustering.py

├── day18\_excel\_report.py

└── README.md

```



Additional Python modules used for advanced clustering, DBSCAN experiments, profiling, and visualization are included in the project directory.



\### Technologies



\- Python

\- pandas

\- NumPy

\- scikit-learn

\- Matplotlib

\- Seaborn

\- SciPy

\- openpyxl

\- pytest

\- Joblib



\### Testing



Automated test suite:



```powershell

python -m pytest ".\\Day18-Unsupervised-Machine-Learning\\tests" -v

```



Result:



\*\*18 passed\*\*



\### Key Takeaways



\- K-Means provided a four-cluster solution with the highest silhouette score among the tested K-Means configurations.

\- Hierarchical clustering offered a useful alternative with a different cluster structure.

\- DBSCAN identified dense groups and outliers, but its high cluster count requires careful interpretation.

\- PCA made high-dimensional results easier to visualize, although two components retained only about 24% of total variance.

\- Combining model evaluation with business profiling provides more useful interpretation than relying on a single clustering metric.



\### Limitations



\- The analysis uses a synthetic retail dataset.

\- Clustering quality depends on feature engineering and scaling.

\- Different algorithms optimize different notions of cluster structure.

\- DBSCAN metrics exclude noise observations.

\- The results should be validated against real-world retail data before operational use.



\---



\*\*Day 18 of the 30-Day Data Skills Training Project\*\*



