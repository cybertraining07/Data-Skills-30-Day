
from openpyxl import load_workbook

file_path = "day08_advanced_sales_report.xlsx"

workbook = load_workbook(file_path)

print("=" * 50)
print("DAY 8 EXCEL REPORT VERIFICATION")
print("=" * 50)

print("\nWORKSHEETS:")
for sheet in workbook.sheetnames:
    worksheet = workbook[sheet]

    print(f"\nSheet: {sheet}")
    print("Rows:", worksheet.max_row)
    print("Columns:", worksheet.max_column)
    print("Frozen panes:", worksheet.freeze_panes)
    print("Auto filter:", worksheet.auto_filter.ref)
    print("Header style:", worksheet["A1"].style_id)

print("\nTotal worksheets:", len(workbook.sheetnames))

if len(workbook.sheetnames) == 7:
    print("PASS: All seven worksheets exist.")
else:
    print("FAIL: Incorrect worksheet count.")

print("\nExcel verification completed.")
