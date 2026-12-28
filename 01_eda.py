
import pandas as pd
import numpy as np

# Load datasets
orders = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

print("=" * 50)
print("QUICK COMMERCE DELIVERY SLA ANALYSIS")
print("=" * 50)

# 1. Dataset shape
print("\n1. DATASET SHAPE")
print("Orders:", orders.shape)
print("Dark Stores:", stores.shape)

# 2. First five records
print("\n2. FIRST FIVE ORDERS")
print(orders.head())

# 3. Column information
print("\n3. COLUMN INFORMATION")
print(orders.info())

# 4. Missing values
print("\n4. MISSING VALUES")
print(orders.isnull().sum())

# 5. City-wise orders
print("\n5. CITY-WISE ORDERS")
print(orders["city"].value_counts())

# 6. Order status
print("\n6. ORDER STATUS")
print(orders["order_status"].value_counts())

# 7. Delivery time statistics
print("\n7. DELIVERY TIME STATISTICS")
print(orders["total_delivery_time_min"].describe())

# 8. SLA performance
print("\n8. SLA PERFORMANCE")
print(orders["sla_met_10_min"].value_counts())

print("\nEDA BASIC ANALYSIS COMPLETED!")