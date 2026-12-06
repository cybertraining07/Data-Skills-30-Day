
import pandas as pd
from pathlib import Path

CLEANED_FILE = Path("cleaned_customer_data.csv")
QUARANTINE_FILE = Path("quarantined_customers.csv")
AUDIT_FILE = Path("cleaning_audit_log.csv")
EXCEL_FILE = Path("day09_customer_quality_report.xlsx")


def load_cleaned():
    return pd.read_csv(
        CLEANED_FILE,
        dtype={"Phone": "string"}
    )


def load_quarantine():
    return pd.read_csv(
        QUARANTINE_FILE,
        dtype={"Phone": "string"}
    )


def test_cleaned_dataset_has_24_records():
    df = load_cleaned()
    assert len(df) == 24


def test_quarantine_has_4_records():
    df = load_quarantine()
    assert len(df) == 4


def test_customer_ids_are_unique():
    df = load_cleaned()
    assert df["Customer_ID"].is_unique


def test_emails_are_unique():
    df = load_cleaned()
    assert not df["Email"].duplicated().any()


def test_all_emails_are_valid():
    df = load_cleaned()

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    assert df["Email"].str.match(pattern).all()


def test_all_ages_are_valid():
    df = load_cleaned()
    assert df["Age"].between(18, 100).all()


def test_names_have_no_extra_spaces():
    df = load_cleaned()
    assert df["Name"].eq(df["Name"].str.strip()).all()


def test_phone_numbers_are_valid_or_missing():
    df = load_cleaned()

    valid = (
        df["Phone"].isna().all()
        or df["Phone"].dropna().str.fullmatch(r"\d{10}").all()
    )

    assert valid


def test_invalid_email_is_quarantined():
    df = load_quarantine()

    assert "invalid-email" in df["Email"].values


def test_invalid_ages_are_quarantined():
    df = load_quarantine()

    invalid_age_records = df[
        df["Age"].notna()
        & ~df["Age"].between(18, 100)
    ]

    expected_customer_ids = {1009, 1023}

    actual_customer_ids = set(
        invalid_age_records["Customer_ID"]
    )

    assert actual_customer_ids == expected_customer_ids


def test_missing_age_is_quarantined():
    df = load_quarantine()

    missing_age_records = df[df["Age"].isna()]

    assert 1006 in missing_age_records["Customer_ID"].values


def test_audit_log_exists():
    assert AUDIT_FILE.exists()


def test_excel_report_exists():
    assert EXCEL_FILE.exists()


def test_excel_has_five_worksheets():
    workbook = pd.ExcelFile(EXCEL_FILE)
    assert len(workbook.sheet_names) == 5


def test_all_original_records_are_accounted_for():
    cleaned = load_cleaned()
    quarantine = load_quarantine()

    assert len(cleaned) + len(quarantine) + 2 == 30
