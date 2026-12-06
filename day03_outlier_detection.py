
import pandas as pd

data = {
    "Order_ID": list(range(5001, 5012)),
    "Sales_Amount": [
        100, 120, 130, 140, 150,
        160, 170, 180, 200, 220,
        1500
    ]
}

df = pd.DataFrame(data)

print("ORIGINAL SALES DATA")
print(df.to_string(index=False))

# Calculate quartiles
q1 = df["Sales_Amount"].quantile(0.25)
q3 = df["Sales_Amount"].quantile(0.75)

# Calculate IQR
iqr = q3 - q1

# Calculate outlier boundaries
lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

# Flag potential outliers
df["Outlier_Status"] = df["Sales_Amount"].apply(
    lambda amount: "Outlier"
    if amount < lower_bound or amount > upper_bound
    else "Normal"
)

print("\nSTATISTICAL RESULTS")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower boundary:", lower_bound)
print("Upper boundary:", upper_bound)

print("\nOUTLIER DETECTION RESULTS")
print(df.to_string(index=False))

# Separate records without deleting outliers
normal_records = df[df["Outlier_Status"] == "Normal"]
outlier_records = df[df["Outlier_Status"] == "Outlier"]

normal_records.to_csv("day03_normal_sales.csv", index=False)
outlier_records.to_csv("day03_sales_outliers_review.csv", index=False)

print("\nSUMMARY")
print("Total records:", len(df))
print("Normal records:", len(normal_records))
print("Potential outliers:", len(outlier_records))

print("\nFiles saved successfully.")
