
import pandas as pd

data = {
    "Order_ID": [3001, 3002, 3003, 3004, 3005, 3006],
    "Order_Date": [
        "2026-01-15",
        "15/01/2026",
        "January 16, 2026",
        "2026/01/20",
        "invalid-date",
        "25/01/2026"
    ]
}

df = pd.DataFrame(data)

print("BEFORE DATE CLEANING")
print(df.to_string(index=False))

# Parse dates using the supported input formats
def parse_date(value):
    if pd.isna(value):
        return pd.NaT

    value = str(value).strip()

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%B %d, %Y",
        "%Y/%m/%d"
    ]

    for date_format in formats:
        try:
            return pd.to_datetime(
                value,
                format=date_format,
                errors="raise"
            )
        except ValueError:
            continue

    return pd.NaT


df["Clean_Date"] = df["Order_Date"].apply(parse_date)

# Identify records requiring review
df["Validation_Status"] = df["Clean_Date"].apply(
    lambda date: "Valid" if pd.notna(date) else "Needs Review"
)

# Standardize valid dates
df["Clean_Date"] = df["Clean_Date"].dt.strftime("%Y-%m-%d")

print("\nAFTER DATE CLEANING")
print(df.to_string(index=False))

# Save results
df.to_csv("day03_cleaned_dates.csv", index=False)

print("\nValidation summary:")
print(df["Validation_Status"].value_counts())

print("\nCleaned dates saved successfully.")
