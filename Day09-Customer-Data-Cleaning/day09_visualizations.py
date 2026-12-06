
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
CLEANED_FILE = Path("cleaned_customer_data.csv")
QUARANTINE_FILE = Path("quarantined_customers.csv")
AUDIT_FILE = Path("cleaning_audit_log.csv")

# Load datasets
cleaned = pd.read_csv(CLEANED_FILE)
quarantine = pd.read_csv(QUARANTINE_FILE)
audit = pd.read_csv(AUDIT_FILE)

# Calculate KPIs
original_records = 30
cleaned_records = len(cleaned)
quarantined_records = len(quarantine)
duplicates_removed = 2

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(
    "CUSTOMER DATA QUALITY DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Record processing summary
labels = ["Cleaned", "Quarantined", "Duplicates Removed"]
values = [
    cleaned_records,
    quarantined_records,
    duplicates_removed
]

axes[0, 0].bar(labels, values)
axes[0, 0].set_title("Customer Record Processing")
axes[0, 0].set_ylabel("Number of Records")

for index, value in enumerate(values):
    axes[0, 0].text(index, value + 0.3, str(value), ha="center")

# Chart 2: Cleaned vs quarantined
axes[0, 1].pie(
    [cleaned_records, quarantined_records],
    labels=["Cleaned", "Quarantined"],
    autopct="%1.1f%%",
    startangle=90
)
axes[0, 1].set_title("Cleaned vs Quarantined Customers")

# Chart 3: Customers by city
city_counts = cleaned["City"].value_counts().sort_values()

city_counts.plot(
    kind="barh",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Cleaned Customers by City")
axes[1, 0].set_xlabel("Number of Customers")
axes[1, 0].set_ylabel("City")

# Chart 4: Age distribution
axes[1, 1].hist(
    cleaned["Age"].dropna(),
    bins=8,
    edgecolor="black"
)

axes[1, 1].set_title("Customer Age Distribution")
axes[1, 1].set_xlabel("Age")
axes[1, 1].set_ylabel("Number of Customers")

# Add KPI summary
fig.text(
    0.5,
    0.015,
    f"Original: {original_records} | "
    f"Cleaned: {cleaned_records} | "
    f"Quarantined: {quarantined_records} | "
    f"Duplicates Removed: {duplicates_removed}",
    ha="center",
    fontsize=11,
    fontweight="bold"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.94])

# Save dashboard
dashboard_file = "day09_customer_quality_dashboard.png"
plt.savefig(dashboard_file, dpi=300, bbox_inches="tight")
plt.close()

# Save a separate city distribution chart
plt.figure(figsize=(10, 6))

city_counts.plot(kind="bar")

plt.title("Customer Distribution by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

city_chart_file = "day09_customer_city_distribution.png"
plt.savefig(city_chart_file, dpi=300, bbox_inches="tight")
plt.close()

print("=" * 55)
print("DAY 9 CUSTOMER DATA VISUALIZATIONS")
print("=" * 55)
print(f"Original records: {original_records}")
print(f"Cleaned records: {cleaned_records}")
print(f"Quarantined records: {quarantined_records}")
print(f"Duplicates removed: {duplicates_removed}")
print()
print(f"Dashboard saved: {dashboard_file}")
print(f"City chart saved: {city_chart_file}")
print()
print("Visualization generation completed successfully.")
