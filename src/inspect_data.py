
# ==========================================
# SUPPLY CHAIN LOGISTICS PROJECT
# FIRST PROGRAM: DATA INSPECTION
# ==========================================

# 1. Import required libraries
import pandas as pd
from pathlib import Path

# 2. Define the dataset location
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder
    / "data"
    / "raw"
    / "DataCoSupplyChainDataset.csv"
)

# 3. Check whether the dataset exists
if not file_path.exists():
    raise FileNotFoundError(
        f"Dataset not found at: {file_path}"
    )

print("=" * 60)
print("SUPPLY CHAIN DATA INSPECTION")
print("=" * 60)

# 4. Load the CSV dataset
df = pd.read_csv(
    file_path,
    encoding="latin-1",
    low_memory=False
)

print("\n1. DATASET LOADED SUCCESSFULLY")

# 5. Display the number of rows and columns
print("\n2. DATASET SHAPE")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 6. Display column names
print("\n3. COLUMN NAMES")
for column in df.columns:
    print(column)

# 7. Display the first five records
print("\n4. FIRST FIVE RECORDS")

safe_columns = [
    "Type",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Shipping Mode",
    "Late_delivery_risk",
    "Category Name"
]

available_columns = [
    column for column in safe_columns
    if column in df.columns
]

print(df[available_columns].head())

# 8. Display data types and non-null counts
print("\n5. DATASET INFORMATION")
df.info()

# 9. Check missing values
print("\n6. MISSING VALUES")
missing_values = df.isnull().sum()

print(
    missing_values[missing_values > 0]
    .sort_values(ascending=False)
)

# 10. Check duplicate records
print("\n7. DUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 11. Analyze delivery delay distribution
print("\n8. DELIVERY DELAY DISTRIBUTION")

if "Late_delivery_risk" in df.columns:

    print(df["Late_delivery_risk"].value_counts())

    print("\nDelivery delay percentages:")

    print(
        df["Late_delivery_risk"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

else:
    print("Late_delivery_risk column not found.")

print("\n" + "=" * 60)
print("DATA INSPECTION COMPLETED")
print("=" * 60)
