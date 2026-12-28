
import pandas as pd

df = pd.read_csv("orders_cleaned.csv")

factors = [
    "traffic_level",
    "is_raining",
    "picker_shortage",
    "rider_shortage",
    "inventory_issue"
]

for factor in factors:
    print(f"\n===== CITY-WISE {factor.upper()} =====")

    result = df.groupby(["city", factor]).agg(
        orders=("order_id", "count"),
        avg_delivery_time=("total_delivery_time_min", "mean"),
        avg_travel_time=("travel_time_min", "mean"),
        avg_picking_time=("picking_time_min", "mean"),
        avg_dispatch_wait=("dispatch_wait_min", "mean"),
        sla_rate=("sla_met_10_min", "mean")
    )

    result["sla_rate"] *= 100

    print(result.round(2))

print("\nCity-wise root cause analysis completed!")