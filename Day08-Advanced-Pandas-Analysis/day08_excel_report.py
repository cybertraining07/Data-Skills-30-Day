
import pandas as pd
from copy import copy

df = pd.read_csv("day08_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

product_summary = df.groupby("Product").agg(
    Orders=("Order_ID", "count"),
    Units_Sold=("Quantity", "sum"),
    Revenue=("Revenue", "sum")
).sort_values("Revenue", ascending=False).round(2)

region_summary = df.groupby("Region").agg(
    Orders=("Order_ID", "count"),
    Revenue=("Revenue", "sum")
).sort_values("Revenue", ascending=False).round(2)

rep_summary = df.groupby("Sales_Rep").agg(
    Orders=("Order_ID", "count"),
    Revenue=("Revenue", "sum")
).sort_values("Revenue", ascending=False).round(2)

segment_summary = df.groupby("Customer_Segment").agg(
    Orders=("Order_ID", "count"),
    Revenue=("Revenue", "sum")
).sort_values("Revenue", ascending=False).round(2)

pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="Region",
    aggfunc="sum",
    fill_value=0,
    margins=True
).round(2)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Orders",
        "Total Units Sold",
        "Total Revenue",
        "Average Order Value",
        "Average Discount"
    ],
    "Value": [
        len(df),
        df["Quantity"].sum(),
        round(df["Revenue"].sum(), 2),
        round(df["Revenue"].mean(), 2),
        round(df["Discount"].mean(), 4)
    ]
})

output_file = "day08_advanced_sales_report.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    kpi_summary.to_excel(writer, sheet_name="KPI Summary", index=False)
    df.to_excel(writer, sheet_name="Raw Sales Data", index=False)
    product_summary.to_excel(writer, sheet_name="Product Analysis")
    region_summary.to_excel(writer, sheet_name="Region Analysis")
    rep_summary.to_excel(writer, sheet_name="Sales Rep Analysis")
    segment_summary.to_excel(writer, sheet_name="Segment Analysis")
    pivot.to_excel(writer, sheet_name="Product Region Pivot")

    for worksheet in writer.book.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for cell in worksheet[1]:
            new_font = copy(cell.font)
            new_font.bold = True
            new_font.color = "FFFFFF"
            cell.font = new_font

            new_fill = copy(cell.fill)
            new_fill.fill_type = "solid"
            new_fill.fgColor = "1F4E78"
            cell.fill = new_fill

        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value)) if cell.value is not None else 0
                for cell in column_cells
            )
            worksheet.column_dimensions[
                column_cells[0].column_letter
            ].width = min(max_length + 3, 30)

print("DAY 8 EXCEL REPORT CREATED")
print("File:", output_file)
print("Worksheets:", 7)
print("Report generated successfully!")
