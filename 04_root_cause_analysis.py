
import pandas as pd

df = pd.read_csv("orders_cleaned.csv")

def analyze_factor(column):
    result = df.groupby(column).agg(
        orders=("order_id", "count"),
        avg_delivery_time=("total_delivery_time_min", "mean"),
        avg_travel_time=("travel_time_min", "mean"),
        avg_picking_time=("picking_time_min", "mean"),
        avg_dispatch_wait=("dispatch_wait_min", "mean"),
        sla_rate=("sla_met_10_min", "mean")
    )

    result["sla_rate"] = result["sla_rate"] * 100

    print(f"\n===== {column.upper()} ANALYSIS =====")
    print(result.round(2))


factors = [
    "traffic_level",
    "is_raining",
    "picker_shortage",
    "rider_shortage",
    "inventory_issue"
]

for factor in factors:
    analyze_factor(factor)

print("\nRoot cause analysis completed!")