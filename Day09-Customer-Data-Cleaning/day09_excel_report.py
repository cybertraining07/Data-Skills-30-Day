
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Load project datasets
cleaned = pd.read_csv(
    "cleaned_customer_data.csv",
    dtype={"Phone": "string"}
)

quarantine = pd.read_csv(
    "quarantined_customers.csv",
    dtype={"Phone": "string"}
)

audit = pd.read_csv("cleaning_audit_log.csv")

# Build KPI summary
summary = pd.DataFrame({
    "Metric": [
        "Original Customer Records",
        "Cleaned Customer Records",
        "Quarantined Customer Records",
        "Duplicate Records Removed",
        "Customers with Missing Phone",
        "Customers with Missing Age",
        "Valid Customer Emails",
        "Total Cleaning Actions"
    ],
    "Value": [
        30,
        len(cleaned),
        len(quarantine),
        2,
        int(cleaned["Phone"].isna().sum()),
        int(cleaned["Age"].isna().sum()),
        int(cleaned["Email"].notna().sum()),
        len(audit)
    ]
})

# Build data quality checks
quality_checks = pd.DataFrame([
    ["No duplicate customer IDs", "PASS" if cleaned["Customer_ID"].is_unique else "FAIL"],
    ["No duplicate emails", "PASS" if not cleaned["Email"].duplicated().any() else "FAIL"],
    ["All email formats valid", "PASS" if cleaned["Email"].str.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$").all() else "FAIL"],
    ["All ages between 18 and 100", "PASS" if cleaned["Age"].between(18, 100).all() else "FAIL"],
    ["All names populated", "PASS" if cleaned["Name"].notna().all() else "FAIL"],
    ["Phone numbers valid or missing", "PASS" if (cleaned["Phone"].isna().all() or cleaned["Phone"].dropna().str.fullmatch(r"\d{10}").all()) else "FAIL"],
    ["No leading or trailing name spaces", "PASS" if cleaned["Name"].eq(cleaned["Name"].str.strip()).all() else "FAIL"],
    ["Four records quarantined", "PASS" if len(quarantine) == 4 else "FAIL"],
    ["All records accounted for", "PASS" if len(cleaned) + len(quarantine) + 2 == 30 else "FAIL"]
], columns=["Quality Check", "Result"])

# Export all worksheets
output_file = "day09_customer_quality_report.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="KPI Summary", index=False)
    cleaned.to_excel(writer, sheet_name="Cleaned Customers", index=False)
    quarantine.to_excel(writer, sheet_name="Quarantined Customers", index=False)
    audit.to_excel(writer, sheet_name="Cleaning Audit Log", index=False)
    quality_checks.to_excel(writer, sheet_name="Data Quality Checks", index=False)

    workbook = writer.book

    # Format each worksheet
    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for cell in worksheet[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF"
            )
            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78"
            )
            cell.alignment = Alignment(
                horizontal="center"
            )

        # Automatically adjust column widths
        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            column_letter = get_column_letter(
                column_cells[0].column
            )

            worksheet.column_dimensions[column_letter].width = min(
                max_length + 4,
                45
            )

print("=" * 60)
print("DAY 9 EXCEL QUALITY REPORT CREATED")
print("=" * 60)
print(f"File: {output_file}")
print(f"Worksheets: {len(workbook.sheetnames)}")

for sheet in workbook.sheetnames:
    print(f"- {sheet}")

print("\nExcel report generated successfully!")
