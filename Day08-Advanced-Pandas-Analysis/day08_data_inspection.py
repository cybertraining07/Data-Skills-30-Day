
import pandas as pd

df = pd.read_csv("day08_sales_data.csv")

print("=" * 55)
print("DAY 8 ADVANCED DATA INSPECTION")
print("=" * 55)

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. COLUMN DATA TYPES")
print(df.dtypes)

print("\n3. STATISTICAL SUMMARY")
print(df.describe())

print("\n4. MISSING VALUES")
print(df.isnull().sum())

print("\n5. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\n6. UNIQUE PRODUCTS")
print(df["Product"].unique())

print("\n7. REVENUE STATISTICS")
print("Total:", round(df["Revenue"].sum(), 2))
print("Average:", round(df["Revenue"].mean(), 2))
print("Maximum:", round(df["Revenue"].max(), 2))
print("Minimum:", round(df["Revenue"].min(), 2))
