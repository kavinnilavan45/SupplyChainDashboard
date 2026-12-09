
# ==========================================
# SUPPLY CHAIN LOGISTICS PROJECT
# STEP 4: ORDER-LEVEL DATA PREPARATION
# ==========================================

import pandas as pd
from pathlib import Path

# 1. Locate project folders
project_folder = Path(__file__).resolve().parent.parent

input_file = (
    project_folder
    / "data"
    / "raw"
    / "datacosupplychaindataset.csv"
)

output_folder = (
    project_folder
    / "data"
    / "processed"
)

output_folder.mkdir(parents=True, exist_ok=True)

# 2. Load original dataset
print("Loading original dataset...")

df = pd.read_csv(
    input_file,
    encoding="latin-1",
    low_memory=False
)

print("Original records:", len(df))
print("Original unique orders:", df["Order Id"].nunique())

# 3. Create the actual delivery-delay target
# 1 = Delivered late
# 0 = Delivered on time or early

df["Actual_Delay"] = (
    df["Days for shipping (real)"]
    > df["Days for shipment (scheduled)"]
).astype(int)

# 4. Verify target consistency within each order
target_consistency = (
    df.groupby("Order Id")["Actual_Delay"]
    .nunique()
)

if (target_consistency > 1).any():
    raise ValueError(
        "Some orders have inconsistent actual-delay labels."
    )

print("\nTarget consistency verified.")

# 5. Convert order date
df["Order_Date"] = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

# 6. Create order-level features
# Only use information available at order time.

df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Weekday"] = df["Order_Date"].dt.dayofweek

# 7. Aggregate item-level records into orders
orders = (
    df.groupby("Order Id")
    .agg(
        Actual_Delay=("Actual_Delay", "first"),

        Order_Date=("Order_Date", "first"),

        Order_Month=("Order_Month", "first"),
        Order_Weekday=("Order_Weekday", "first"),

        Shipping_Mode=("Shipping Mode", "first"),
        Scheduled_Days=(
            "Days for shipment (scheduled)", "first"
        ),

        Payment_Type=("Type", "first"),
        Customer_Segment=("Customer Segment", "first"),

        Market=("Market", "first"),
        Order_Region=("Order Region", "first"),
        Order_Country=("Order Country", "first"),

        Number_of_Items=("Order Item Id", "count"),

        Number_of_Products=(
            "Order Item Cardprod Id", "nunique"
        ),

        Number_of_Categories=(
            "Category Name", "nunique"
        ),

        Total_Quantity=("Order Item Quantity", "sum"),

        Average_Product_Price=(
            "Order Item Product Price", "mean"
        ),

        Average_Discount=(
            "Order Item Discount", "mean"
        ),

        Total_Discount=("Order Item Discount", "sum"),

        Average_Discount_Rate=(
            "Order Item Discount Rate", "mean"
        )
    )
    .reset_index()
)

# 8. Check missing values in the prepared data
print("\nMissing values before cleaning:")

print(
    orders.isnull().sum()[
        orders.isnull().sum() > 0
    ]
)

# 9. Remove records with missing essential values
essential_columns = [
    "Actual_Delay",
    "Order_Date",
    "Shipping_Mode",
    "Scheduled_Days",
    "Market",
    "Order_Region"
]

before_cleaning = len(orders)

orders = orders.dropna(
    subset=essential_columns
).copy()

print(
    "\nRecords removed due to missing essential values:",
    before_cleaning - len(orders)
)

# 10. Sort orders chronologically
orders = orders.sort_values(
    "Order_Date"
).reset_index(drop=True)

# 11. Verify final dataset
print("\n" + "=" * 60)
print("ORDER-LEVEL DATASET SUMMARY")
print("=" * 60)

print("Total orders:", len(orders))
print("Total columns:", len(orders.columns))

print("\nTarget distribution:")
print(orders["Actual_Delay"].value_counts())

print("\nTarget percentages:")
print(
    orders["Actual_Delay"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nPrepared dataset columns:")
print(orders.columns.tolist())

# 12. Save prepared dataset
output_file = (
    output_folder
    / "orders_prepared.csv"
)

orders.to_csv(
    output_file,
    index=False
)

print("\nPrepared dataset saved successfully:")
print(output_file)

print("\n" + "=" * 60)
print("DATA PREPARATION COMPLETED")
print("=" * 60)
