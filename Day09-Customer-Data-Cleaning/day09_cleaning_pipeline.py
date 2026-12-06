
import pandas as pd
import re

# Load raw customer data
df = pd.read_csv("raw_customer_data.csv")

original_count = len(df)
audit_log = []

def log_action(action, count, details):
    audit_log.append({
        "Action": action,
        "Records_Affected": count,
        "Details": details
    })

# 1. Standardize text fields
text_columns = ["Name", "City", "Province", "Country"]

for column in text_columns:
    df[column] = df[column].str.strip().str.title()

df["Email"] = df["Email"].str.strip().str.lower()

log_action(
    "Text standardization",
    len(df),
    "Trimmed spaces and standardized capitalization"
)

# 2. Normalize phone numbers
def normalize_phone(phone):
    if pd.isna(phone):
        return None

    digits = re.sub(r"\D", "", str(phone))

    if len(digits) == 10:
        return digits

    if len(digits) == 11 and digits.startswith("1"):
        return digits[1:]

    return None

df["Phone"] = df["Phone"].apply(normalize_phone)

log_action(
    "Phone normalization",
    int(df["Phone"].isna().sum()),
    "Standardized 10-digit phone numbers; invalid or missing numbers set to null"
)

# 3. Remove duplicate customers by email
before = len(df)

df = df.drop_duplicates(
    subset=["Email"],
    keep="first"
)

removed = before - len(df)

log_action(
    "Duplicate removal",
    removed,
    "Removed repeated customer email addresses"
)

# 4. Validate email addresses
email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

valid_email = df["Email"].fillna("").str.match(email_pattern)

invalid_email = df.loc[~valid_email].copy()
df = df.loc[valid_email].copy()

log_action(
    "Email validation",
    len(invalid_email),
    "Invalid email records moved to quarantine"
)

# 5. Validate customer ages
valid_age = df["Age"].between(18, 100)

invalid_age = df.loc[~valid_age].copy()
df = df.loc[valid_age].copy()

log_action(
    "Age validation",
    len(invalid_age),
    "Missing or out-of-range ages moved to quarantine"
)

# 6. Save cleaned and quarantined datasets
quarantine = pd.concat(
    [invalid_email, invalid_age]
).drop_duplicates(subset=["Customer_ID"])

df.to_csv("cleaned_customer_data.csv", index=False)
quarantine.to_csv("quarantined_customers.csv", index=False)

# 7. Save audit log
audit = pd.DataFrame(audit_log)
audit.to_csv("cleaning_audit_log.csv", index=False)

# 8. Print results
print("=" * 60)
print("CUSTOMER DATA CLEANING COMPLETED")
print("=" * 60)

print(f"Original records: {original_count}")
print(f"Cleaned records: {len(df)}")
print(f"Quarantined records: {len(quarantine)}")
print(f"Records removed as duplicates: {removed}")

print("\nCLEANED DATA PREVIEW")
print(df.head(10).to_string(index=False))

print("\nQUARANTINED CUSTOMERS")
print(quarantine[
    ["Customer_ID", "Name", "Email", "Age"]
].to_string(index=False))

print("\nAUDIT LOG")
print(audit.to_string(index=False))

print("\nFiles created:")
print("- cleaned_customer_data.csv")
print("- quarantined_customers.csv")
print("- cleaning_audit_log.csv")
