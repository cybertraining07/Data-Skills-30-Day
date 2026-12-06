
import pandas as pd

# Load transaction dataset
df = pd.read_csv("customer_transactions.csv")

df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"]
)

# Set analysis reference date
analysis_date = (
    df["Transaction_Date"].max()
    + pd.Timedelta(days=1)
)

print("=" * 65)
print("DAY 10 CUSTOMER RFM SEGMENTATION ANALYSIS")
print("=" * 65)

# 1. Calculate RFM metrics for each customer
rfm = (
    df.groupby("Customer_ID")
    .agg(
        Recency=(
            "Transaction_Date",
            lambda x: (analysis_date - x.max()).days
        ),
        Frequency=("Transaction_ID", "count"),
        Monetary=("Purchase_Amount", "sum")
    )
    .reset_index()
)

# 2. Calculate RFM scores
# Lower recency is better, so reverse its score.
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

# Higher frequency is better.
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

# Higher monetary value is better.
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

# 3. Calculate combined RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

# 4. Assign customer segments
def assign_segment(row):

    r = row["R_Score"]
    f = row["F_Score"]
    m = row["M_Score"]

    if r >= 3 and f >= 3 and m >= 3:
        return "Champions"

    elif r >= 3 and f >= 3:
        return "Loyal Customers"

    elif r >= 3 and f <= 2:
        return "Potential Loyalists"

    elif r <= 2 and f >= 3:
        return "At Risk"

    elif r <= 2 and f <= 2:
        return "Hibernating"

    else:
        return "Need Attention"


rfm["Customer_Segment"] = rfm.apply(
    assign_segment,
    axis=1
)

# 5. Sort customers by total RFM score
rfm = rfm.sort_values(
    by=["RFM_Score", "Monetary"],
    ascending=[False, False]
)

# 6. Export RFM results
rfm.to_csv(
    "day10_customer_rfm_segments.csv",
    index=False
)

# 7. Display summary
print("\n1. RFM METRICS")
print("-" * 65)

print(
    rfm[
        ["Recency", "Frequency", "Monetary"]
    ].describe().round(2)
)

print("\n2. CUSTOMER SEGMENT DISTRIBUTION")
print("-" * 65)

segment_summary = (
    rfm.groupby("Customer_Segment")
    .agg(
        Customers=("Customer_ID", "count"),
        Average_Monetary=("Monetary", "mean"),
        Total_Revenue=("Monetary", "sum")
    )
    .sort_values("Customers", ascending=False)
)

print(segment_summary.round(2))

print("\n3. TOP 10 CUSTOMERS")
print("-" * 65)

print(
    rfm[
        [
            "Customer_ID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Customer_Segment"
        ]
    ].head(10).to_string(index=False)
)

print("\n4. BUSINESS SUMMARY")
print("-" * 65)

print(f"Total customers analyzed: {len(rfm)}")
print(f"Analysis reference date: {analysis_date.date()}")
print(f"Total customer revenue: ${rfm['Monetary'].sum():,.2f}")
print(
    "Highest-value segment:",
    segment_summary["Total_Revenue"].idxmax()
)

print("\nRFM segmentation completed successfully.")
print("Results saved: day10_customer_rfm_segments.csv")
