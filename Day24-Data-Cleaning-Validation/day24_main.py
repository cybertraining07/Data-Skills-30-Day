
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "raw_customer_data.csv"


def load_data(file_path=DATA_FILE):
    """Load customer data without silently converting malformed values."""
    return pd.read_csv(file_path, dtype=str, keep_default_na=True)


def validate_data(df):
    """Run data-quality checks and return an auditable issue report."""
    issues = []

    def add_issue(row_index, customer_id, column, issue_type, value, message):
        issues.append({
            "row_index": row_index,
            "customer_id": customer_id,
            "column": column,
            "issue_type": issue_type,
            "value": value,
            "message": message,
        })

    # Missing values
    for column in df.columns:
        for index in df.index[df[column].isna()]:
            add_issue(
                index, df.at[index, "customer_id"], column,
                "missing_value", None, f"{column} is missing"
            )

    # Duplicate records
    duplicate_mask = df.duplicated(keep="first")
    for index in df.index[duplicate_mask]:
        add_issue(
            index, df.at[index, "customer_id"], "record",
            "duplicate_record", str(df.loc[index].to_dict()),
            "Duplicate customer record"
        )

    # Field-level validation
    for index, row in df.iterrows():
        customer_id = row.get("customer_id")

        # Age
        age = pd.to_numeric(row.get("age"), errors="coerce")
        if pd.notna(row.get("age")):
            if pd.isna(age):
                add_issue(index, customer_id, "age", "invalid_type",
                          row["age"], "Age must be numeric")
            elif not 0 <= age <= 120:
                add_issue(index, customer_id, "age", "out_of_range",
                          row["age"], "Age must be between 0 and 120")

        # Annual income
        income = pd.to_numeric(row.get("annual_income"), errors="coerce")
        if pd.notna(row.get("annual_income")):
            if pd.isna(income):
                add_issue(index, customer_id, "annual_income",
                          "invalid_type", row["annual_income"],
                          "Annual income must be numeric")
            elif income < 0:
                add_issue(index, customer_id, "annual_income",
                          "negative_value", row["annual_income"],
                          "Annual income cannot be negative")

        # Purchases
        purchases = pd.to_numeric(row.get("purchases"), errors="coerce")
        if pd.notna(row.get("purchases")):
            if pd.isna(purchases):
                add_issue(index, customer_id, "purchases",
                          "invalid_type", row["purchases"],
                          "Purchases must be numeric")
            elif purchases < 0:
                add_issue(index, customer_id, "purchases",
                          "negative_value", row["purchases"],
                          "Purchases cannot be negative")

        # Email
        email = row.get("email")
        if pd.notna(email) and (
            "@" not in email or "." not in email.split("@")[-1]
        ):
            add_issue(index, customer_id, "email", "invalid_format",
                      email, "Email address format is invalid")

        # Signup date
        signup_date = row.get("signup_date")
        if pd.notna(signup_date):
            parsed_date = pd.to_datetime(signup_date, errors="coerce")
            if pd.isna(parsed_date):
                add_issue(index, customer_id, "signup_date",
                          "invalid_date", signup_date,
                          "Signup date is not a valid date")

    return pd.DataFrame(issues, columns=[
        "row_index", "customer_id", "column",
        "issue_type", "value", "message"
    ])


def main():
    df = load_data()
    report = validate_data(df)

    print("=" * 60)
    print("DAY 24 — DATA CLEANING & VALIDATION ASSISTANT")
    print("=" * 60)
    print(f"Records scanned: {len(df)}")
    print(f"Columns scanned: {len(df.columns)}")
    print(f"Quality issues found: {len(report)}")

    if not report.empty:
        print("\nIssues by type:")
        print(report["issue_type"].value_counts().to_string())

        output_file = PROJECT_DIR / "outputs" / "data_quality_issues.csv"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        report.to_csv(output_file, index=False)
        print(f"\nIssue report saved: {output_file}")


if __name__ == "__main__":
    main()
