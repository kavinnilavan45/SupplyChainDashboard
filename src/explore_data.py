# ==========================================
# SUPPLY CHAIN LOGISTICS PROJECT
# SECOND PROGRAM: EXPLORATORY DATA ANALYSIS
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
print("SUPPLY CHAIN EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 2. Basic numerical statistics
print("\n1. NUMERICAL SUMMARY")

columns_to_summarize = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Sales",
    "Order Item Quantity",
    "Order Item Discount",
    "Order Profit Per Order"
]

print(df[columns_to_summarize].describe().round(2))

# 3. Delivery risk by shipping mode
print("\n2. DELIVERY RISK BY SHIPPING MODE")

risk_by_shipping = pd.crosstab(
    df["Shipping Mode"],
    df["Late_delivery_risk"],
    normalize="index"
) * 100

risk_by_shipping = risk_by_shipping.round(2)

risk_by_shipping.columns = [
    "Not at risk (%)",
    "At risk (%)"
]

print(risk_by_shipping)

# 4. Delivery risk by order region
print("\n3. DELIVERY RISK BY REGION")

risk_by_region = pd.crosstab(
    df["Order Region"],
    df["Late_delivery_risk"],
    normalize="index"
) * 100

risk_by_region["At risk (%)"] = (
    risk_by_region[1].round(2)
)

print(
    risk_by_region[["At risk (%)"]]
    .sort_values("At risk (%)", ascending=False)
)

# 5. Actual versus scheduled shipping days
print("\n4. SHIPPING TIME ANALYSIS")

df["Shipping Difference"] = (
    df["Days for shipping (real)"]
    - df["Days for shipment (scheduled)"]
)

print(
    "Average actual shipping days:",
    round(df["Days for shipping (real)"].mean(), 2)
)

print(
    "Average scheduled shipping days:",
    round(df["Days for shipment (scheduled)"].mean(), 2)
)

print(
    "Average difference (actual - scheduled):",
    round(df["Shipping Difference"].mean(), 2)
)

print("\nShipping difference distribution:")
print(df["Shipping Difference"].value_counts().sort_index())

# 6. Order volume by product category
print("\n5. TOP 10 PRODUCT CATEGORIES")

top_categories = (
    df["Category Name"]
    .value_counts()
    .head(10)
)

print(top_categories)

# 7. Order volume by market
print("\n6. ORDERS BY MARKET")
print(df["Market"].value_counts())

# 8. Convert order date to datetime
print("\n7. ORDER DATE ANALYSIS")

df["Order Date"] = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

print(
    "Dates successfully converted:",
    df["Order Date"].notna().sum()
)

monthly_orders = (
    df.dropna(subset=["Order Date"])
    .groupby(df["Order Date"].dt.to_period("M"))
    .size()
)

print("\nMonthly order counts:")
print(monthly_orders.head(15))

# 9. Save useful analysis summaries
output_folder = project_folder / "reports"
output_folder.mkdir(parents=True, exist_ok=True)

risk_by_shipping.to_csv(
    output_folder / "risk_by_shipping_mode.csv"
)

top_categories.to_csv(
    output_folder / "top_product_categories.csv"
)

monthly_orders.to_csv(
    output_folder / "monthly_orders.csv"
)

print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS COMPLETED")
print("Summary files saved in the reports folder.")
print("=" * 60)