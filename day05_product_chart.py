
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD SALES DATA
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")

# ==========================================
# 2. CALCULATE REVENUE BY PRODUCT
# ==========================================

product_revenue = df.groupby("Product")["Revenue"].sum()

product_revenue = product_revenue.sort_values(
    ascending=False
)

# ==========================================
# 3. CREATE BAR CHART
# ==========================================

plt.figure(figsize=(10, 6))

bars = plt.bar(
    product_revenue.index,
    product_revenue.values
)

# Add revenue labels above bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"${height:,.0f}",
        ha="center",
        va="bottom"
    )

# ==========================================
# 4. FORMAT CHART
# ==========================================

plt.title("Total Revenue by Product", fontsize=16)
plt.xlabel("Product", fontsize=12)
plt.ylabel("Revenue ($)", fontsize=12)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# ==========================================
# 5. SAVE CHART
# ==========================================

plt.savefig(
    "day05_product_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("Product revenue chart saved successfully.")
print("\nPRODUCT REVENUE")
print(product_revenue)
