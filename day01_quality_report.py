
import pandas as pd

# Load original and cleaned datasets
original = pd.read_csv("sales_data.csv")
cleaned = pd.read_csv("clean_sales_data.csv")
review = pd.read_csv("records_for_review.csv")

# Calculate quality metrics
report = {
    "Metric": [
        "Original row count",
        "Original column count",
        "Missing product values",
        "Missing quantity values",
        "Duplicate rows detected",
        "Clean records retained",
        "Records requiring review",
        "Clean dataset missing values"
    ],
    "Result": [
        len(original),
        len(original.columns),
        original["Product"].isna().sum(),
        original["Quantity"].isna().sum(),
        original.duplicated().sum(),
        len(cleaned),
        len(review),
        cleaned.isna().sum().sum()
    ]
}

report_df = pd.DataFrame(report)

# Save report
report_df.to_csv("data_quality_report.csv", index=False)

print("===== DATA QUALITY REPORT =====")
print(report_df.to_string(index=False))

print("\nReport saved as data_quality_report.csv")
