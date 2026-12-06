
import pandas as pd

data = {
    "Order_ID": [
        8001, 8002, 8003, 8004, 8005,
        8006, 8007, 8008, 8009, 8010,
        8011, 8012, 8013, 8014, 8015,
        8016, 8017, 8018, 8019, 8020,
        8021, 8022, 8023, 8024, 8025,
        8026, 8027, 8028, 8029, 8030
    ],
    "Order_Date": [
        "2026-01-05", "2026-01-08", "2026-01-12",
        "2026-01-15", "2026-01-20", "2026-01-23",
        "2026-02-02", "2026-02-05", "2026-02-10",
        "2026-02-14", "2026-02-18", "2026-02-22",
        "2026-03-01", "2026-03-04", "2026-03-09",
        "2026-03-12", "2026-03-15", "2026-03-18",
        "2026-03-20", "2026-03-22", "2026-03-25",
        "2026-03-27", "2026-03-28", "2026-03-29",
        "2026-03-30", "invalid-date", "2026-03-31",
        "2026-03-31", "2026-03-31", "2026-03-31"
    ],
    "Customer": [
        "John", "Mary", "Peter", "Sarah", "David",
        "Linda", "James", "Michael", "Anna", "Robert",
        "Emma", "Daniel", "Sophia", "William", "Olivia",
        "Noah", "Ava", "Liam", "Isabella", "Mason",
        "Mia", None, "Lucas", "Charlotte", "Ethan",
        "Grace", "Henry", "Amelia", "Jack", "Ella"
    ],
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Laptop", "Monitor",
        "Mouse", "Laptop", "Keyboard", "Monitor", "Mouse",
        "Laptop", "Monitor", "Keyboard", "Laptop", "Mouse",
        "Monitor", "Laptop", "Keyboard", "Mouse", "Laptop",
        "Monitor", "Keyboard", "Laptop", "Mouse", "Monitor",
        "Laptop", "Keyboard", "Mouse", "Laptop", "Monitor"
    ],
    "Region": [
        "Canada", "USA", "Canada", "UK", "USA",
        "Canada", "UK", "USA", "Canada", "UK",
        "USA", "Canada", "UK", "USA", "Canada",
        "UK", "USA", "Canada", "UK", "USA",
        "Canada", "UK", "USA", "Canada", "UK",
        "USA", "Canada", "UK", "USA", "Canada"
    ],
    "Quantity": [
        2, 5, 3, 1, 2, 4, 2, 3, 1, 6,
        2, 2, 4, 1, 8, 2, 3, 5, 4, 2,
        1, 3, 2, 7, 1, 2, -3, 5, None, 2
    ],
    "Unit_Price": [
        900, 25, 80, 950, 450, 25, 900, 80, 450, 25,
        900, 450, 80, 900, 25, 450, 900, 80, 25, 900,
        450, 80, 900, 25, 450, 900, 80, 25, 900, 450
    ],
    "Sales_Amount": [
        1800, 125, 240, 950, 900, 100, 1800, 240, 450, 150,
        1800, 900, 320, 900, 200, 900, 2700, 400, 100, 1800,
        450, 240, 1800, 175, 450, 1800, -240, 125, 9000, 900
    ]
}

df = pd.DataFrame(data)

# Add an exact duplicate transaction
df = pd.concat([df, df.iloc[[2]]], ignore_index=True)

# Save the raw dataset
df.to_csv("raw_sales_data.csv", index=False)

print("BUSINESS SALES DATASET CREATED")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nDATA PREVIEW")
print(df.head())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nRaw dataset saved as raw_sales_data.csv")
