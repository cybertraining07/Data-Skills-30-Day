import pandas as pd

df = pd.read_csv("day04_sales_dataset.csv")

output_file = "day06_sales_data.xlsx"

df.to_excel(
    output_file,
    index=False,
    sheet_name="Sales Data"
)

print("Excel workbook created successfully.")
print("File:", output_file)
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nFIRST FIVE RECORDS")
print(df.head())