
import pandas as pd

customers = [
    [1001, " John Smith ", "JOHN.SMITH@gmail.com", "416-555-0101", "Toronto", "Ontario", "Canada", 35],
    [1002, "MARY JOHNSON", "mary.johnson@yahoo.com", "6475550102", "toronto", "ontario", "Canada", 29],
    [1003, "David Brown", "david.brown@gmail.com", "905-555-0103", "Ottawa", "Ontario", "Canada", 42],
    [1004, "Sarah Wilson", "sarah.wilson@gmail.com", None, "Hamilton", "Ontario", "Canada", 31],
    [1005, "Michael Davis", "michael.davis@gmail.com", "519-555-0105", "London", "Ontario", "Canada", 38],
    [1006, "Emily Taylor", "emily.taylor@gmail.com", "416-555-0106", "Toronto", "Ontario", "Canada", None],
    [1007, "Robert Anderson", "robert.anderson@gmail.com", "416-555-0107", "Toronto", "Ontario", "Canada", 45],
    [1008, "Jessica Thomas", "jessica.thomas@gmail.com", "647-555-0108", "Mississauga", "Ontario", "Canada", 27],
    [1009, "William Moore", "william.moore@gmail.com", "905-555-0109", "Brampton", "Ontario", "Canada", 150],
    [1010, "Olivia Martin", "olivia.martin@gmail.com", "416-555-0110", "Toronto", "Ontario", "Canada", 33],
    [1011, "Daniel Lee", "daniel.lee@gmail.com", "519-555-0111", "London", "Ontario", "Canada", 40],
    [1012, "Sophia White", "sophia.white@gmail.com", "416-555-0112", "Toronto", "Ontario", "Canada", 26],
    [1013, "James Harris", "invalid-email", "647-555-0113", "Vaughan", "Ontario", "Canada", 51],
    [1014, "Isabella Clark", "isabella.clark@gmail.com", "416-555-0114", "Toronto", "Ontario", "Canada", 24],
    [1015, "Benjamin Lewis", "benjamin.lewis@gmail.com", "905-555-0115", "Markham", "Ontario", "Canada", 37],
    [1016, " Ava Walker ", "ava.walker@gmail.com ", "4165550116", " toronto ", " ontario ", "canada", 30],
    [1017, "Ethan Hall", "ethan.hall@gmail.com", "416-555-0117", "Toronto", "Ontario", "Canada", 34],
    [1018, "Mia Allen", "mia.allen@gmail.com", None, "Ottawa", "Ontario", "Canada", 28],
    [1019, "Alexander Young", "alexander.young@gmail.com", "416-555-0119", "Toronto", "Ontario", "Canada", 39],
    [1020, "Charlotte King", "charlotte.king@gmail.com", "647-555-0120", "Mississauga", "Ontario", "Canada", 32],
    [1021, "John Smith", "JOHN.SMITH@gmail.com", "416-555-0101", "Toronto", "Ontario", "Canada", 35],
    [1022, "Lucas Wright", "lucas.wright@gmail.com", "905-555-0122", "Brampton", "Ontario", "Canada", 41],
    [1023, "Amelia Scott", "amelia.scott@gmail.com", "416-555-0123", "Toronto", "Ontario", "Canada", -5],
    [1024, "Henry Green", "henry.green@gmail.com", "519-555-0124", "London", "Ontario", "Canada", 36],
    [1025, "Ella Baker", "ella.baker@gmail.com", "416-555-0125", "Toronto", "Ontario", "Canada", 25],
    [1026, "Jack Adams", "jack.adams@gmail.com", "647-555-0126", "Mississauga", "Ontario", "Canada", 44],
    [1027, "Grace Nelson", "grace.nelson@gmail.com", "416-555-0127", "Toronto", "Ontario", "Canada", 29],
    [1028, "Samuel Carter", "samuel.carter@gmail.com", "905-555-0128", "Brampton", "Ontario", "Canada", 48],
    [1029, "Chloe Mitchell", "chloe.mitchell@gmail.com", "416-555-0129", "Toronto", "Ontario", "Canada", 22],
    [1030, "Jack Adams", "jack.adams@gmail.com", "647-555-0126", "Mississauga", "Ontario", "Canada", 44],
]

columns = [
    "Customer_ID",
    "Name",
    "Email",
    "Phone",
    "City",
    "Province",
    "Country",
    "Age"
]

df = pd.DataFrame(customers, columns=columns)

df.to_csv("raw_customer_data.csv", index=False)

print("=" * 50)
print("CUSTOMER DATASET CREATED")
print("=" * 50)
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Missing values: {df.isna().sum().sum()}")
print(f"Duplicate records: {df.duplicated().sum()}")
print("\nDataset preview:")
print(df.head(10).to_string(index=False))
print("\nSaved: raw_customer_data.csv")
