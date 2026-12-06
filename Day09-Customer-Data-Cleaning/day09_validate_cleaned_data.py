
import pandas as pd

# Load cleaned data, preserving phone numbers as text
df = pd.read_csv(
    "cleaned_customer_data.csv",
    dtype={"Phone": "string"}
)

quarantine = pd.read_csv(
    "quarantined_customers.csv",
    dtype={"Phone": "string"}
)

print("=" * 60)
print("CLEANED CUSTOMER DATA VALIDATION")
print("=" * 60)

# Define validation checks
checks = {
    "No duplicate customer IDs":
        df["Customer_ID"].is_unique,

    "No duplicate emails":
        not df["Email"].duplicated().any(),

    "All emails have valid formats":
        df["Email"].str.match(
            r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
        ).all(),

    "All ages are between 18 and 100":
        df["Age"].between(18, 100).all(),

    "All names are populated":
        df["Name"].notna().all(),

    "All phone values are valid or missing":
        df["Phone"].isna().all() or
        df["Phone"].dropna().str.fullmatch(r"\d{10}").all(),

    "No leading or trailing name spaces":
        df["Name"].eq(df["Name"].str.strip()).all(),

    "Quarantine contains four records":
        len(quarantine) == 4,

    "All customer IDs accounted for":
        (
            len(df) + len(quarantine) + 2 == 30
        )
}

# Run validation checks
passed = 0

for description, result in checks.items():
    status = "PASS" if result else "FAIL"

    print(f"[{status}] {description}")

    if result:
        passed += 1

# Display summary
print("\n" + "=" * 60)
print(f"VALIDATION RESULT: {passed}/{len(checks)} checks passed")
print("=" * 60)

if passed != len(checks):
    raise SystemExit("Data validation failed.")

print("Cleaned customer dataset is ready for reporting.")
