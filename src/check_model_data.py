
# ==========================================
# SUPPLY CHAIN LOGISTICS PROJECT
# MODEL DATA VALIDATION
# ==========================================

import pandas as pd
from pathlib import Path

# 1. Locate and load the dataset
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder
    / "data"
    / "raw"
    / "datacosupplychaindataset.csv"
)

df = pd.read_csv(
    file_path,
    encoding="latin-1",
    low_memory=False
)

print("=" * 60)
print("MODEL DATA VALIDATION")
print("=" * 60)

# 2. Compare existing risk label with actual delay
df["Actually Late"] = (
    df["Days for shipping (real)"]
    > df["Days for shipment (scheduled)"]
).astype(int)

print("\n1. TARGET LABEL VS SHIPPING PERFORMANCE")

print(
    pd.crosstab(
        df["Late_delivery_risk"],
        df["Actually Late"],
        rownames=["Late_delivery_risk"],
        colnames=["Actually Late"]
    )
)

# 3. Check existing risk-label consistency within orders
target_counts = (
    df.groupby("Order Id")["Late_delivery_risk"]
    .nunique()
)

print("\n2. EXISTING RISK CONSISTENCY WITHIN ORDERS")

print(
    "Total unique orders:",
    df["Order Id"].nunique()
)

print(
    "Orders with inconsistent risk labels:",
    (target_counts > 1).sum()
)

# 4. Check actual-delay consistency within orders
actual_delay_counts = (
    df.groupby("Order Id")["Actually Late"]
    .nunique()
)

print("\n3. ACTUAL DELAY CONSISTENCY WITHIN ORDERS")

print(
    "Orders with inconsistent actual delay:",
    (actual_delay_counts > 1).sum()
)

# 5. Check date range
print("\n4. ORDER DATE RANGE")

order_dates = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

print("Earliest order:", order_dates.min())
print("Latest order:", order_dates.max())

# 6. Check shipping modes
print("\n5. SHIPPING MODE COUNTS")
print(df["Shipping Mode"].value_counts())

# 7. Check markets
print("\n6. MARKET COUNTS")
print(df["Market"].value_counts())

# 8. Check customer segments
print("\n7. CUSTOMER SEGMENT COUNTS")
print(df["Customer Segment"].value_counts())

# 9. Check scheduled shipping days
print("\n8. SCHEDULED SHIPPING DAYS")

print(
    df["Days for shipment (scheduled)"]
    .value_counts()
    .sort_index()
)

print("\n" + "=" * 60)
print("MODEL DATA VALIDATION COMPLETED")
print("=" * 60)
