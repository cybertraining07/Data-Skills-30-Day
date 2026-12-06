
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD SALES DATA
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# 2. CALCULATE MONTHLY REVENUE
# ==========================================

monthly_revenue = df.groupby(
    df["Date"].dt.month
)["Revenue"].sum()

# Convert month numbers to names
monthly_revenue.index = monthly_revenue.index.map(
    {
        1: "January",
        2: "February",
        3: "March"
    }
)

print("MONTHLY REVENUE")
print(monthly_revenue)

# ==========================================
# 3. CREATE LINE CHART
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2
)

# Add revenue labels
for month, revenue in monthly_revenue.items():
    plt.text(
        month,
        revenue,
        f"${revenue:,.0f}",
        ha="center",
        va="bottom"
    )

# ==========================================
# 4. FORMAT CHART
# ==========================================

plt.title("Monthly Revenue Trend", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue ($)", fontsize=12)

plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()

# ==========================================
# 5. SAVE CHART
# ==========================================

plt.savefig(
    "day05_monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nMonthly revenue chart saved successfully.")
