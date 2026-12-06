
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Load project data
clean = pd.read_csv("day07_clean_records.csv")
review = pd.read_csv("day07_review_records.csv")
product = pd.read_csv("day07_product_summary.csv", index_col=0)
region = pd.read_csv("day07_region_summary.csv", index_col=0)
monthly = pd.read_csv("day07_monthly_summary.csv", index_col=0)

# Calculate KPIs
total_revenue = clean["Sales_Amount"].sum()
total_orders = clean["Order_ID"].nunique()
total_units = clean["Quantity"].sum()
average_order_value = total_revenue / total_orders

kpis = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Units Sold",
        "Average Order Value"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_units,
        average_order_value
    ]
})

# Create Excel workbook
output_file = "day07_business_analytics_report.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    kpis.to_excel(writer, sheet_name="KPI Summary", index=False)
    clean.to_excel(writer, sheet_name="Clean Records", index=False)
    review.to_excel(writer, sheet_name="Review Records", index=False)
    product.to_excel(writer, sheet_name="Product Summary")
    region.to_excel(writer, sheet_name="Region Summary")
    monthly.to_excel(writer, sheet_name="Monthly Summary")

    workbook = writer.book

    # Professional formatting
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78"
    )
    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )
    thin_border = Border(
        bottom=Side(style="thin", color="D9E2F3")
    )

    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        # Format headers
        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )
            cell.border = thin_border

        worksheet.row_dimensions[1].height = 24

        # Adjust column widths
        for column_cells in worksheet.columns:
            column_letter = get_column_letter(
                column_cells[0].column
            )

            max_length = 0
            for cell in column_cells:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            worksheet.column_dimensions[
                column_letter
            ].width = min(max(max_length + 3, 14), 32)

        # Format currency columns
        for row in worksheet.iter_rows(min_row=2):
            for cell in row:
                if cell.column == 1 and cell.value is not None:
                    cell.alignment = Alignment(
                        horizontal="left"
                    )

        headers = {
            cell.value: cell.column
            for cell in worksheet[1]
        }

        currency_columns = [
            "Sales_Amount",
            "Unit_Price",
            "Revenue"
        ]

        for column_name in currency_columns:
            if column_name in headers:
                col_number = headers[column_name]

                for row_number in range(2, worksheet.max_row + 1):
                    worksheet.cell(
                        row=row_number,
                        column=col_number
                    ).number_format = '$#,##0.00'

    # Format KPI values
    kpi_sheet = workbook["KPI Summary"]

    for row_number in range(2, kpi_sheet.max_row + 1):
        metric = kpi_sheet.cell(row_number, 1).value
        value_cell = kpi_sheet.cell(row_number, 2)

        if metric in ["Total Revenue", "Average Order Value"]:
            value_cell.number_format = '$#,##0.00'
        elif metric == "Total Units Sold":
            value_cell.number_format = '#,##0.0'
        else:
            value_cell.number_format = '#,##0'

print("=" * 50)
print("EXCEL BUSINESS REPORT CREATED")
print("=" * 50)
print("File:", output_file)
print("Sheets:", len(workbook.sheetnames))

for sheet_name in workbook.sheetnames:
    print("-", sheet_name)

print("\nExcel report created successfully.")
