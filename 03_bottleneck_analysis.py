
import pandas as pd

# Load cleaned data
df = pd.read_csv("orders_cleaned.csv")

# Delivery process components
components = [
    "picking_time_min",
    "packing_time_min",
    "dispatch_wait_min",
    "travel_time_min"
]

# Calculate average time for each component
avg_time = df[components].mean().sort_values(ascending=False)

print("\n===== DELIVERY BOTTLENECK ANALYSIS =====")

print("\nAverage Time by Delivery Stage:")
print(avg_time.round(2))

# Calculate percentage contribution
total_component_time = avg_time.sum()

contribution = (avg_time / total_component_time) * 100

print("\nTime Contribution (%):")
print(contribution.round(2).sort_values(ascending=False))

# City-wise analysis
print("\n===== CITY-WISE AVERAGE TIME =====")

city_analysis = df.groupby("city")[components].mean()

print(city_analysis.round(2))

# Save results
avg_time.to_csv("bottleneck_analysis.csv")

city_analysis.to_csv("city_bottleneck_analysis.csv")

print("\nBottleneck analysis completed successfully!")