
from openpyxl import load_workbook
from pathlib import Path

FILE = Path("day10_customer_segmentation_report.xlsx")

print("=" * 60)
print("DAY 10 EXCEL REPORT VERIFICATION")
print("=" * 60)

assert FILE.exists(), "Excel report does not exist."

workbook = load_workbook(FILE)

expected_sheets = [
    "Executive Summary",
    "Customer RFM",
    "Segment Summary",
    "Product Categories",
    "Monthly Revenue"
]

assert workbook.sheetnames == expected_sheets

for worksheet in workbook.worksheets:

    print(f"\nWorksheet: {worksheet.title}")
    print(f"Dimensions: {worksheet.max_row} rows x {worksheet.max_column} columns")
    print(f"Frozen panes: {worksheet.freeze_panes}")
    print(f"Auto filter: {worksheet.auto_filter.ref}")

    assert worksheet.freeze_panes == "A2"
    assert worksheet.auto_filter.ref is not None

    header = worksheet["A1"]

    assert header.font.bold, f"{worksheet.title}: Header is not bold."

    font_color = header.font.color

    assert font_color is not None, (
        f"{worksheet.title}: Header font color is missing."
    )

    assert font_color.type == "rgb", (
        f"{worksheet.title}: Unexpected font color type."
    )

    color_value = font_color.rgb[-6:].upper()

    assert color_value == "FFFFFF", (
        f"{worksheet.title}: Header font is not white. "
        f"Found {font_color.rgb}"
    )

    assert header.fill.fgColor.rgb[-6:].upper() == "1F4E78"

# Verify worksheet record counts
assert workbook["Executive Summary"].max_row == 9
assert workbook["Customer RFM"].max_row == 101
assert workbook["Segment Summary"].max_row == 6
assert workbook["Product Categories"].max_row == 7
assert workbook["Monthly Revenue"].max_row > 1

print("\n" + "=" * 60)
print("VERIFICATION RESULTS")
print("=" * 60)

print("Five worksheets: PASS")
print("Customer RFM records: PASS")
print("Customer segment summary: PASS")
print("Product category summary: PASS")
print("Monthly revenue data: PASS")
print("Header formatting: PASS")
print("Frozen panes and filters: PASS")

print("\nExcel report verification PASSED.")
