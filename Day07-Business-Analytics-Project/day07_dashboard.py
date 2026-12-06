
import pandas as pd
import matplotlib.pyplot as plt

# Load business summaries
product = pd.read_csv("day07_product_summary.csv")
region = pd.read_csv("day07_region_summary.csv")
monthly = pd.read_csv("day07_monthly_summary.csv")

# 1. Revenue by product
plt.figure(figsize=(9, 5))
plt.bar(product["Product"], product["Revenue"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("day07_product_revenue.png")
plt.close()

# 2. Revenue by region
plt.figure(figsize=(7, 7))
plt.pie(
    region["Revenue"],
    labels=region["Region"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Revenue Share by Region")
plt.tight_layout()
plt.savefig("day07_region_revenue.png")
plt.close()

# 3. Monthly revenue
plt.figure(figsize=(9, 5))
plt.plot(
    monthly["Month"],
    monthly["Revenue"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.grid(True)
plt.tight_layout()
plt.savefig("day07_monthly_revenue.png")
plt.close()

# 4. Combined dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

axes[0, 0].bar(product["Product"], product["Revenue"])
axes[0, 0].set_title("Revenue by Product")
axes[0, 0].set_ylabel("Revenue ($)")

axes[0, 1].pie(
    region["Revenue"],
    labels=region["Region"],
    autopct="%1.1f%%",
    startangle=90
)
axes[0, 1].set_title("Revenue Share by Region")

axes[1, 0].plot(
    monthly["Month"],
    monthly["Revenue"],
    marker="o"
)
axes[1, 0].set_title("Monthly Revenue Trend")
axes[1, 0].set_ylabel("Revenue ($)")
axes[1, 0].grid(True)

axes[1, 1].axis("off")
axes[1, 1].text(
    0.1, 0.75,
    "BUSINESS PERFORMANCE",
    fontsize=16,
    weight="bold"
)
axes[1, 1].text(
    0.1, 0.55,
    "Total Revenue: $20,675.00\n"
    "Total Orders: 26\n"
    "Units Sold: 80\n"
    "Average Order Value: $795.19",
    fontsize=13,
    linespacing=1.8
)

fig.suptitle("Day 7 Business Analytics Dashboard", fontsize=18)
plt.tight_layout()
plt.savefig("day07_business_dashboard.png", dpi=150)
plt.close()

print("DAY 7 DASHBOARD CREATED")
print("=" * 40)
print("1. day07_product_revenue.png")
print("2. day07_region_revenue.png")
print("3. day07_monthly_revenue.png")
print("4. day07_business_dashboard.png")
print("\nAll four visualizations saved successfully.")
