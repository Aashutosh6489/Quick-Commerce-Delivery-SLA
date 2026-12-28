
import pandas as pd
import numpy as np

# Load raw data
df = pd.read_csv("orders_raw.csv")

print("INITIAL DATA:", df.shape)

# 1. Check duplicate orders
print("\nDuplicate Order IDs:")
print(df["order_id"].duplicated().sum())

# 2. Remove duplicate orders
df = df.drop_duplicates(subset="order_id", keep="first")

# 3. Convert timestamps into datetime
df["order_timestamp"] = pd.to_datetime(
    df["order_timestamp"], errors="coerce"
)

df["delivered_timestamp"] = pd.to_datetime(
    df["delivered_timestamp"], errors="coerce"
)

# 4. Handle missing distance values
median_distance = df["distance_km"].median()

df["distance_km"] = df["distance_km"].fillna(
    median_distance
)

# 5. Keep only delivered orders for delivery analysis
df = df[df["order_status"] == "Delivered"].copy()

# 6. Recalculate SLA
df["sla_met_10_min"] = (
    df["total_delivery_time_min"] <= 10
)

# 7. Check cleaned data
print("\nCLEANED DATA:", df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nSLA PERFORMANCE:")
print(df["sla_met_10_min"].value_counts())

# 8. Save cleaned dataset
df.to_csv("orders_cleaned.csv", index=False)

print("\nData cleaning completed successfully!")
print("Cleaned file saved as orders_cleaned.csv")