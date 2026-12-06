
from openpyxl import load_workbook
from pathlib import Path

file_path = Path("day09_customer_quality_report.xlsx")

print("=" * 60)
print("DAY 9 EXCEL REPORT VERIFICATION")
print("=" * 60)

if not file_path.exists():
    raise FileNotFoundError(file_path)

workbook = load_workbook(file_path)

expected_sheets = [
    "KPI Summary",
    "Cleaned Customers",
    "Quarantined Customers",
    "Cleaning Audit Log",
    "Data Quality Checks"
]

# Check worksheet names
assert workbook.sheetnames == expected_sheets

for worksheet in workbook.worksheets:
    print(f"\nWorksheet: {worksheet.title}")
    print(f"Rows: {worksheet.max_row}")
    print(f"Columns: {worksheet.max_column}")
    print(f"Freeze panes: {worksheet.freeze_panes}")
    print(f"Auto filter: {worksheet.auto_filter.ref}")

    # Verify header formatting
    header_style = worksheet["A1"].fill.fgColor.rgb
    assert worksheet["A1"].font.bold
    assert worksheet.freeze_panes == "A2"
    assert worksheet.auto_filter.ref is not None

    print(f"Header style: {header_style}")

# Verify specific record counts
assert workbook["Cleaned Customers"].max_row == 25
assert workbook["Quarantined Customers"].max_row == 5
assert workbook["Data Quality Checks"].max_row == 10

# Verify all quality checks passed
quality_sheet = workbook["Data Quality Checks"]

results = [
    quality_sheet.cell(row, 2).value
    for row in range(2, quality_sheet.max_row + 1)
]

assert all(result == "PASS" for result in results)

print("\n" + "=" * 60)
print("VERIFICATION PASSED")
print(f"Total worksheets: {len(workbook.sheetnames)}")
print(f"Quality checks: {len(results)}/{len(results)} PASS")
print("Excel workbook structure and formatting verified.")
print("=" * 60)
