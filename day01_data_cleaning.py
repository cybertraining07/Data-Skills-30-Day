
import pandas as pd

# Load the original dataset
df = pd.read_csv("sales_data.csv")

print("--- ORIGINAL DATA ---")
print(df)

# 1. Count missing values
print("\n--- MISSING VALUES BEFORE CLEANING ---")
print(df.isnull().sum())

# 2. Count duplicates
print("\n--- DUPLICATES BEFORE CLEANING ---")
print(df.duplicated().sum())

# 3. Remove exact duplicate rows
df = df.drop_duplicates()

# 4. Keep incomplete records for review
incomplete_records = df[df.isnull().any(axis=1)].copy()

# 5. Keep complete records
clean_records = df.dropna().copy()

# 6. Save separate outputs
clean_records.to_csv("clean_sales_data.csv", index=False)
incomplete_records.to_csv("records_for_review.csv", index=False)

# 7. Print results
print("\n--- CLEAN RECORDS ---")
print(clean_records)

print("\n--- RECORDS FOR REVIEW ---")
print(incomplete_records)

print("\n--- FINAL SUMMARY ---")
print("Original rows:", len(pd.read_csv("sales_data.csv")))
print("Rows after duplicate removal:", len(df))
print("Complete records:", len(clean_records))
print("Records requiring review:", len(incomplete_records))
