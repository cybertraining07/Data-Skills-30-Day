
import pandas as pd
import matplotlib.pyplot as plt

# Load RFM results
rfm = pd.read_csv("day10_customer_rfm_segments.csv")

print("=" * 60)
print("DAY 10 CUSTOMER SEGMENTATION DASHBOARD")
print("=" * 60)

# Segment summaries
segment_summary = (
    rfm.groupby("Customer_Segment")
    .agg(
        Customers=("Customer_ID", "count"),
        Revenue=("Monetary", "sum")
    )
    .sort_values("Revenue", ascending=False)
)

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 11))

fig.suptitle(
    "CUSTOMER SEGMENTATION AND RFM ANALYSIS",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Customer segment distribution
segment_counts = (
    rfm["Customer_Segment"]
    .value_counts()
    .sort_values(ascending=True)
)

segment_counts.plot(
    kind="barh",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Customers by Segment")
axes[0, 0].set_xlabel("Number of Customers")
axes[0, 0].set_ylabel("Segment")

# Chart 2: Revenue by segment
segment_summary["Revenue"].plot(
    kind="bar",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Revenue by Customer Segment")
axes[0, 1].set_xlabel("Customer Segment")
axes[0, 1].set_ylabel("Revenue ($)")
axes[0, 1].tick_params(axis="x", rotation=35)

# Chart 3: Recency versus monetary value
for segment in rfm["Customer_Segment"].unique():
    segment_data = rfm[
        rfm["Customer_Segment"] == segment
    ]

    axes[1, 0].scatter(
        segment_data["Recency"],
        segment_data["Monetary"],
        label=segment,
        alpha=0.7
    )

axes[1, 0].set_title("Recency vs Customer Spending")
axes[1, 0].set_xlabel("Recency (Days)")
axes[1, 0].set_ylabel("Monetary Value ($)")
axes[1, 0].legend(fontsize=8)

# Chart 4: Frequency distribution
axes[1, 1].hist(
    rfm["Frequency"],
    bins=10,
    edgecolor="black"
)

axes[1, 1].set_title("Customer Purchase Frequency")
axes[1, 1].set_xlabel("Number of Transactions")
axes[1, 1].set_ylabel("Number of Customers")

# KPI footer
total_customers = len(rfm)
total_revenue = rfm["Monetary"].sum()
champions = (
    rfm["Customer_Segment"] == "Champions"
).sum()

fig.text(
    0.5,
    0.015,
    f"Customers: {total_customers} | "
    f"Revenue: ${total_revenue:,.2f} | "
    f"Champions: {champions}",
    ha="center",
    fontsize=12,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.94])

# Save dashboard
dashboard_file = "day10_customer_segmentation_dashboard.png"

plt.savefig(
    dashboard_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Save separate segment revenue chart
plt.figure(figsize=(11, 6))

segment_summary["Revenue"].sort_values().plot(
    kind="barh"
)

plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Revenue ($)")
plt.ylabel("Customer Segment")
plt.tight_layout()

plt.savefig(
    "day10_segment_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(f"Total customers: {total_customers}")
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Champions: {champions}")
print()
print(f"Dashboard saved: {dashboard_file}")
print("Revenue chart saved: day10_segment_revenue.png")
print()
print("Dashboard generation completed successfully.")
