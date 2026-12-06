
import pandas as pd

# Sample dataset with inconsistent text
data = {
    "Customer": [
        "  JOHN SMITH",
        "john smith ",
        "Mary Johnson",
        "MARY JOHNSON ",
        " peter brown ",
        "PETER BROWN"
    ],
    "City": [
        "WINDSOR",
        "Windsor ",
        "TORONTO",
        "Toronto ",
        " london",
        "LONDON "
    ],
    "Status": [
        "ACTIVE",
        "active ",
        "Inactive",
        "INACTIVE ",
        " active",
        "Active "
    ]
}

df = pd.DataFrame(data)

print("BEFORE CLEANING")
print(df.to_string(index=False))

# Remove leading and trailing spaces
for column in ["Customer", "City", "Status"]:
    df[column] = df[column].str.strip()

# Standardize capitalization
df["Customer"] = df["Customer"].str.title()
df["City"] = df["City"].str.title()
df["Status"] = df["Status"].str.title()

print("\nAFTER CLEANING")
print(df.to_string(index=False))

# Save cleaned dataset
df.to_csv("day03_standardized_text.csv", index=False)

print("\nCleaned dataset saved successfully.")
