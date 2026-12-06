
import pandas as pd

data = {
    "Employee_ID": [101, 102, 103, 104, 104, 105],
    "Employee_Name": ["John", "Mary", "Peter", "Sarah", "Sarah", None],
    "Department": ["Sales", "IT", "HR", "Sales", "Sales", "IT"],
    "Salary": [4500, 5200, None, 4800, 4800, 5000]
}

df = pd.DataFrame(data)

df.to_excel("day06_employee_raw.xlsx", index=False)

print("ORIGINAL DATA")
print(df)

# Remove exact duplicates
df = df.drop_duplicates()

# Remove records missing essential employee information
df = df.dropna(subset=["Employee_ID", "Employee_Name"])

# Calculate overall median before filling missing salaries
overall_median = df["Salary"].median()

# Fill using department median first
df["Salary"] = df.groupby("Department")["Salary"].transform(
    lambda group: group.fillna(group.median())
)

# Use overall median if department median is unavailable
df["Salary"] = df["Salary"].fillna(overall_median)

# Save cleaned Excel file
df.to_excel("day06_employee_cleaned.xlsx", index=False)

print("\nCLEANED DATA")
print(df)

print("\nCLEANING SUMMARY")
print("Original rows: 6")
print("Cleaned rows:", len(df))
print("Remaining missing values:", df.isnull().sum().sum())
print("Peter's filled salary:", df.loc[df["Employee_ID"] == 103, "Salary"].iloc[0])

print("\nCleaned Excel file saved successfully.")
