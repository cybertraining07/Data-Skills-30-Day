
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD SALES DATA
# ==========================================

df = pd.read_csv("day04_sales_dataset.csv")

# ==========================================
# 2. CALCULATE REVENUE BY REGION
# ==========================================

region_revenue = df.groupby("Region")["Revenue"].sum()

region_revenue = region_revenue.sort_values(
    ascending=False
)

# ==========================================
# 3. CREATE PIE CHART
# ==========================================

plt.figure(figsize=(8, 8))

plt.pie(
    region_revenue.values,
    labels=region_revenue.index,
    autopct="%1.1f%%",
    startangle=90
)

# ==========================================
# 4. FORMAT CHART
# ==========================================

plt.title(
    "Revenue Contribution by Region",
    fontsize=16
)

plt.axis("equal")

plt.tight_layout()

# ==========================================
# 5. SAVE CHART
# ==========================================

plt.savefig(
    "day05_region_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("REGIONAL REVENUE")
print(region_revenue)

print("\nRegional revenue chart saved successfully.")
