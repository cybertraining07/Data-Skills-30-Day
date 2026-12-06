
import pandas as pd

# =====================================================
# 1. RAW BUSINESS DATASET
# =====================================================

data = {
    "Order_ID": [6001, 6002, 6003, 6003, 6004, 6005, 6006, 6007],
    "Customer": [
        " JOHN SMITH ",
        "mary johnson",
        "PETER BROWN",
        "PETER BROWN",
        "sarah white ",
        "DAVID GREEN",
        "jane wilson",
        "  ROBERT KING"
    ],
    "City": [
        "WINDSOR",
        "Toronto ",
        " london",
        "LONDON",
        "WINDSOR ",
        "TORONTO",
        "London",
        "WINDSOR"
    ],
    "Order_Date": [
        "2026-02-01",
        "02/02/2026",
        "February 3, 2026",
        "February 3, 2026",
        "2026/02/04",
        "invalid-date",
        "2026-02-06",
        "2026-02-07"
    ],
    "Quantity": [2, 3, 1, 1, -1, 4, 2, 1],
    "Price": [900, 25, 80, 80, 450, 30, 150, 120],
    "Sales_Amount": [1800, 75, 80, 80, -450, 120, 3000, 120]
}

df = pd.DataFrame(data)

print("ORIGINAL DATASET")
print(df.to_string(index=False))


# =====================================================
# 2. STANDARDIZE TEXT
# =====================================================

df["Customer"] = df["Customer"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()


# =====================================================
# 3. CLEAN INCONSISTENT DATE FORMATS
# =====================================================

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
        except (ValueError, TypeError):
            continue

    return pd.NaT


df["Clean_Date"] = df["Order_Date"].apply(parse_date)


# =====================================================
# 4. DETECT DUPLICATE BUSINESS RECORDS
# =====================================================

df["Duplicate_Order_ID"] = df.duplicated(
    subset=["Order_ID"],
    keep=False
)


# =====================================================
# 5. VALIDATE QUANTITY AND PRICE
# =====================================================

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

df["Sales_Amount"] = pd.to_numeric(
    df["Sales_Amount"],
    errors="coerce"
)

df["Invalid_Quantity"] = (
    df["Quantity"].isna()
    | (df["Quantity"] <= 0)
)

df["Invalid_Price"] = (
    df["Price"].isna()
    | (df["Price"] <= 0)
)


# =====================================================
# 6. VALIDATE SALES CALCULATIONS
# =====================================================

expected_sales = df["Quantity"] * df["Price"]

df["Sales_Mismatch"] = (
    df["Sales_Amount"].isna()
    | ~(
        (df["Sales_Amount"] - expected_sales).abs()
        < 0.000001
    )
)


# =====================================================
# 7. DETECT SALES OUTLIERS USING IQR
# =====================================================

q1 = df["Sales_Amount"].quantile(0.25)
q3 = df["Sales_Amount"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

df["Sales_Outlier"] = (
    (df["Sales_Amount"] < lower_bound)
    | (df["Sales_Amount"] > upper_bound)
)

print("\nOUTLIER BOUNDARIES")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower boundary:", lower_bound)
print("Upper boundary:", upper_bound)


# =====================================================
# 8. COMBINE ALL VALIDATION RULES
# =====================================================

df["Needs_Review"] = (
    df["Clean_Date"].isna()
    | df["Duplicate_Order_ID"]
    | df["Invalid_Quantity"]
    | df["Invalid_Price"]
    | df["Sales_Outlier"]
    | df["Sales_Mismatch"]
)

df["Final_Status"] = df["Needs_Review"].map({
    True: "Needs Review",
    False: "Valid"
})


# =====================================================
# 9. STANDARDIZE OUTPUT DATE FORMAT
# =====================================================

df["Clean_Date"] = df["Clean_Date"].dt.strftime("%Y-%m-%d")


# =====================================================
# 10. SEPARATE VALID AND REVIEW RECORDS
# =====================================================

clean_records = df[
    df["Final_Status"] == "Valid"
].copy()

review_records = df[
    df["Final_Status"] == "Needs Review"
].copy()


# =====================================================
# 11. EXPORT RESULTS
# =====================================================

df.to_csv(
    "day03_pipeline_all_results.csv",
    index=False
)

clean_records.to_csv(
    "day03_pipeline_clean_records.csv",
    index=False
)

review_records.to_csv(
    "day03_pipeline_review_records.csv",
    index=False
)


# =====================================================
# 12. GENERATE QUALITY SUMMARY
# =====================================================

print("\nPIPELINE SUMMARY")

print("Original records:", len(df))
print("Valid records:", len(clean_records))
print("Records requiring review:", len(review_records))

print(
    "Duplicate order records:",
    df["Duplicate_Order_ID"].sum()
)

print(
    "Invalid quantity records:",
    df["Invalid_Quantity"].sum()
)

print(
    "Invalid price records:",
    df["Invalid_Price"].sum()
)

print(
    "Invalid dates:",
    df["Clean_Date"].isna().sum()
)

print(
    "Potential sales outliers:",
    df["Sales_Outlier"].sum()
)

print(
    "Sales calculation mismatches:",
    df["Sales_Mismatch"].sum()
)


# =====================================================
# 13. DISPLAY FINAL RESULTS
# =====================================================

print("\nFINAL RESULTS")

print(
    df[
        [
            "Order_ID",
            "Customer",
            "Clean_Date",
            "Sales_Mismatch",
            "Sales_Outlier",
            "Final_Status"
        ]
    ].to_string(index=False)
)


# =====================================================
# 14. COMPLETION MESSAGE
# =====================================================

print("\nOUTPUT FILES CREATED:")
print("- day03_pipeline_all_results.csv")
print("- day03_pipeline_clean_records.csv")
print("- day03_pipeline_review_records.csv")

print("\nData cleaning pipeline completed successfully.")
