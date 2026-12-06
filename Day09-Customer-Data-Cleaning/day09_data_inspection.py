
import pandas as pd

df = pd.read_csv("raw_customer_data.csv")

print("=" * 60)
print("CUSTOMER DATA QUALITY INSPECTION")
print("=" * 60)

print("\n1. DATASET DIMENSIONS")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\n2. COLUMN DATA TYPES")
print(df.dtypes)

print("\n3. MISSING VALUES")
missing = df.isna().sum()
print(missing[missing > 0])

print("\n4. POTENTIAL DUPLICATES")
print("Duplicate customer emails:", df["Email"].str.strip().str.lower().duplicated().sum())
print("Duplicate customer phones:", df["Phone"].duplicated().sum())

print("\n5. UNIQUE VALUES")
for column in ["City", "Province", "Country"]:
    print(f"{column}: {df[column].nunique()}")

print("\n6. AGE STATISTICS")
print(df["Age"].describe())

print("\n7. INVALID EMAIL CANDIDATES")
valid_email = df["Email"].fillna("").str.strip().str.match(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)
print(df.loc[~valid_email, ["Customer_ID", "Name", "Email"]].to_string(index=False))

print("\n8. INVALID AGE CANDIDATES")
invalid_age = df["Age"].notna() & ~df["Age"].between(18, 100)
print(df.loc[invalid_age, ["Customer_ID", "Name", "Age"]].to_string(index=False))

print("\nInspection completed.")
