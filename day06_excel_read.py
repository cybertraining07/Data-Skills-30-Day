
import pandas as pd

# Read the Excel workbook
df = pd.read_excel("day06_sales_data.xlsx", sheet_name="Sales Data")

print("EXCEL FILE LOADED SUCCESSFULLY")

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nTOTAL REVENUE")
print(f"${df['Revenue'].sum():,.2f}")

print("\nREGIONAL REVENUE")
print(df.groupby("Region")["Revenue"].sum())
