
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD SALES DATA
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# 2. CALCULATE BUSINESS METRICS
# ==========================================

total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()

product_revenue = df.groupby("Product")["Revenue"].sum()
product_revenue = product_revenue.sort_values(ascending=False)

region_revenue = df.groupby("Region")["Revenue"].sum()
region_revenue = region_revenue.sort_values(ascending=False)

monthly_revenue = df.groupby(
    df["Date"].dt.month
)["Revenue"].sum()

monthly_revenue.index = monthly_revenue.index.map(
    {
        1: "January",
        2: "February",
        3: "March"
    }
)

# ==========================================
# 3. CREATE DASHBOARD
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fig.suptitle(
    "BUSINESS SALES PERFORMANCE DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# ==========================================
# 4. PRODUCT REVENUE BAR CHART
# ==========================================

axes[0, 0].bar(
    product_revenue.index,
    product_revenue.values
)

axes[0, 0].set_title("Revenue by Product")
axes[0, 0].set_ylabel("Revenue ($)")
axes[0, 0].tick_params(axis="x", rotation=15)

# ==========================================
# 5. REGIONAL REVENUE PIE CHART
# ==========================================

axes[0, 1].pie(
    region_revenue.values,
    labels=region_revenue.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[0, 1].set_title("Revenue by Region")

# ==========================================
# 6. MONTHLY REVENUE LINE CHART
# ==========================================

axes[1, 0].plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2
)

axes[1, 0].set_title("Monthly Revenue Trend")
axes[1, 0].set_ylabel("Revenue ($)")
axes[1, 0].grid(True, linestyle="--", alpha=0.5)

# ==========================================
# 7. BUSINESS KPI SUMMARY
# ==========================================

axes[1, 1].axis("off")

kpi_text = (
    f"TOTAL REVENUE\n${total_revenue:,.2f}\n\n"
    f"TOTAL ORDERS\n{total_orders}\n\n"
    f"TOTAL UNITS SOLD\n{total_units}"
)

axes[1, 1].text(
    0.5,
    0.5,
    kpi_text,
    ha="center",
    va="center",
    fontsize=17,
    fontweight="bold"
)

# ==========================================
# 8. FINAL FORMATTING
# ==========================================

plt.tight_layout(rect=[0, 0, 1, 0.95])

# ==========================================
# 9. SAVE DASHBOARD
# ==========================================

plt.savefig(
    "day05_sales_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Sales dashboard saved successfully.")

print("\nBUSINESS SUMMARY")
print("Total Revenue: $", total_revenue)
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)
