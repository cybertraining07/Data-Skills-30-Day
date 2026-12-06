
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Load cleaned Excel data
df = pd.read_excel("day06_employee_cleaned.xlsx")

# Create a formatted workbook
output_file = "day06_employee_professional_report.xlsx"

df.to_excel(output_file, index=False, sheet_name="Employee Report")

# Open workbook with OpenPyXL
workbook = load_workbook(output_file)
worksheet = workbook["Employee Report"]

# Format header row
for cell in worksheet[1]:
    cell.font = Font(bold=True, color="FFFFFF", size=11)
    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )
    cell.alignment = Alignment(horizontal="center")

# Format salary column
for cell in worksheet["D"][1:]:
    cell.number_format = '$#,##0.00'

# Add borders
thin_border = Border(
    bottom=Side(style="thin", color="D9E2F3")
)

for row in worksheet.iter_rows():
    for cell in row:
        cell.border = thin_border

# Automatically adjust column widths
for column in worksheet.columns:
    max_length = max(
        len(str(cell.value or "")) for cell in column
    )
    column_letter = get_column_letter(column[0].column)
    worksheet.column_dimensions[column_letter].width = max_length + 4

# Freeze header row
worksheet.freeze_panes = "A2"

# Enable filters
worksheet.auto_filter.ref = worksheet.dimensions

# Save workbook
workbook.save(output_file)

print("Professional Excel report created successfully.")
print("File:", output_file)
print("Header formatting: Applied")
print("Salary currency formatting: Applied")
print("Column widths: Adjusted")
print("Filters: Enabled")
print("Freeze panes: A2")
