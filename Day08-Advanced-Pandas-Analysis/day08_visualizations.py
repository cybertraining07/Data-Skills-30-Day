
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("day08_sales_data.csv")

# 1. Revenue by product
product_revenue = df.groupby("Product")["Revenue"].sum().sort_values()

plt.figure(figsize=(10, 6))
product_revenue.plot(kind="barh")
plt.title("Revenue by Product")
plt.xlabel("Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("day08_product_revenue.png", dpi=150)
plt.close()

# 2. Revenue by region
region_revenue = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 6))
region_revenue.plot(kind="bar")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("day08_region_revenue.png", dpi=150)
plt.close()

# 3. Revenue by sales representative
rep_revenue = df.groupby("Sales_Rep")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 6))
rep_revenue.plot(kind="bar")
plt.title("Sales Representative Performance")
plt.xlabel("Sales Representative")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("day08_sales_rep_revenue.png", dpi=150)
plt.close()

# 4. Overall dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

product_revenue.plot(kind="barh", ax=axes[0, 0], title="Revenue by Product")
region_revenue.plot(kind="bar", ax=axes[0, 1], title="Revenue by Region")
rep_revenue.plot(kind="bar", ax=axes[1, 0], title="Revenue by Sales Representative")

monthly_revenue = df.copy()
monthly_revenue["Order_Date"] = pd.to_datetime(monthly_revenue["Order_Date"])
monthly_revenue["Month"] = monthly_revenue["Order_Date"].dt.to_period("M").astype(str)

monthly_revenue.groupby("Month")["Revenue"].sum().plot(
    kind="line",
    marker="o",
    ax=axes[1, 1],
    title="Monthly Revenue"
)

fig.suptitle("DAY 8 BUSINESS PERFORMANCE DASHBOARD", fontsize=16)
plt.tight_layout()
plt.savefig("day08_business_dashboard.png", dpi=150)
plt.close()

print("DAY 8 VISUALIZATIONS CREATED")
print("1. day08_product_revenue.png")
print("2. day08_region_revenue.png")
print("3. day08_sales_rep_revenue.png")
print("4. day08_business_dashboard.png")
print("All four charts saved successfully!")
