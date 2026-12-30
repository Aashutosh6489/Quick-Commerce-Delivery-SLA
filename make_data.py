"""
Synthetic starter-data generator for Quick-Commerce Delivery SLA Diagnostic.
IMPORTANT: These are simulated learning data, NOT official Blinkit or public-company records.

Run:
    python make_data.py

This creates:
    orders_raw.csv
    dark_stores.csv
"""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N_ORDERS = 5000
OUT = Path(__file__).resolve().parent

def main():
    rng = np.random.default_rng(SEED)

    store_rows = [
        ("MUM_DS_01", "Mumbai", "Andheri West", "Mumbai_West", 19.1364, 72.8296),
        ("MUM_DS_02", "Mumbai", "Bandra", "Mumbai_West", 19.0600, 72.8360),
        ("MUM_DS_03", "Mumbai", "Powai", "Mumbai_Central", 19.1176, 72.9060),
        ("MUM_DS_04", "Mumbai", "Dadar", "Mumbai_Central", 19.0178, 72.8478),
        ("MUM_DS_05", "Mumbai", "Borivali", "Mumbai_North", 19.2307, 72.8567),
        ("BLR_DS_01", "Bengaluru", "Indiranagar", "Bengaluru_East", 12.9784, 77.6408),
        ("BLR_DS_02", "Bengaluru", "Koramangala", "Bengaluru_South", 12.9352, 77.6245),
        ("BLR_DS_03", "Bengaluru", "Whitefield", "Bengaluru_East", 12.9698, 77.7500),
        ("BLR_DS_04", "Bengaluru", "HSR Layout", "Bengaluru_South", 12.9116, 77.6474),
        ("BLR_DS_05", "Bengaluru", "Malleshwaram", "Bengaluru_North", 13.0035, 77.5700),
    ]
    stores = pd.DataFrame(store_rows, columns=[
        "dark_store_id", "city", "store_area", "dark_store_cluster",
        "store_lat", "store_lon"
    ])
    stores["picker_capacity_per_hour"] = rng.integers(35, 56, len(stores))
    stores["rider_capacity_per_hour"] = rng.integers(28, 46, len(stores))
    stores["active"] = True
    stores.to_csv(OUT / "dark_stores.csv", index=False)

    city = rng.choice(["Mumbai", "Bengaluru"], N_ORDERS, p=[0.52, 0.48])
    store_ids = []
    for c in city:
        options = stores.loc[stores.city == c, "dark_store_id"].to_numpy()
        store_ids.append(rng.choice(options))
    store_ids = np.array(store_ids)
    store_map = stores.set_index("dark_store_id")
    store_area = np.array([store_map.loc[s, "store_area"] for s in store_ids])
    cluster = np.array([store_map.loc[s, "dark_store_cluster"] for s in store_ids])

    hour = rng.choice(
        np.arange(8, 24), N_ORDERS,
        p=[.025,.025,.035,.045,.055,.06,.065,.06,.055,.055,.07,.095,.11,.105,.085,.055]
    )
    dates = pd.Timestamp("2026-10-01") + pd.to_timedelta(
        rng.integers(0, 30, N_ORDERS), unit="D"
    )
    order_ts = dates + pd.to_timedelta(hour, unit="h") + pd.to_timedelta(
        rng.integers(0, 60, N_ORDERS), unit="m"
    )
    weekend = np.asarray(pd.Series(order_ts).dt.day_of_week >= 5)

    categories = np.array([
        "Dairy & Bakery", "Fruits & Vegetables", "Snacks",
        "Beverages", "Personal Care", "Household"
    ])
    category = rng.choice(categories, N_ORDERS, p=[.19,.18,.22,.16,.13,.12])
    distance = np.clip(rng.gamma(2.0, 0.9, N_ORDERS) + 0.3, 0.3, 7.5)
    items = rng.integers(1, 16, N_ORDERS)
    basket = np.round(rng.lognormal(5.0, 0.55, N_ORDERS), 2)
    raining = rng.random(N_ORDERS) < np.where(hour >= 17, .24, .12)
    traffic = rng.choice(["Low", "Medium", "High"], N_ORDERS, p=[.25,.48,.27])
    traffic_extra = np.select([traffic == "Low", traffic == "Medium"], [0, 1.8], default=4.8)
    rain_extra = raining * rng.uniform(1.5, 4.5, N_ORDERS)
    peak_extra = np.isin(hour, [12,13,19,20,21]) * rng.uniform(.5, 3.0, N_ORDERS)

    picker_shortage = rng.random(N_ORDERS) < .10
    rider_shortage = rng.random(N_ORDERS) < .13
    inventory_issue = rng.random(N_ORDERS) < .07

    picking = np.maximum(1, rng.gamma(2.0, 1.25, N_ORDERS) + items * .22)
    picking += picker_shortage * rng.uniform(2, 5.5, N_ORDERS)
    picking += inventory_issue * rng.uniform(1, 3, N_ORDERS)
    packing = np.maximum(.7, rng.normal(1.8, .55, N_ORDERS) + items * .045)
    dispatch = np.maximum(.2, rng.gamma(1.7, 1.15, N_ORDERS) + (hour >= 18) * 1.6)
    dispatch += rider_shortage * rng.uniform(2, 6, N_ORDERS)
    travel = distance / .32 + traffic_extra + rain_extra + peak_extra + rng.normal(0, 1.5, N_ORDERS)
    travel = np.maximum(2, travel)

    total = picking + packing + dispatch + travel
    cancelled = rng.random(N_ORDERS) < .025
    status = np.where(cancelled, "Cancelled", "Delivered")
    delivered_ts = pd.Series(order_ts) + pd.to_timedelta(
        np.where(cancelled, np.nan, total), unit="m"
    )

    order_ids = np.array([f"ORD{i:06d}" for i in range(1, N_ORDERS + 1)], dtype=object)
    dup_idx = rng.choice(N_ORDERS, 8, replace=False)
    order_ids[dup_idx] = order_ids[dup_idx - 1]
    distance = distance.astype(float)
    missing_idx = rng.choice(N_ORDERS, 18, replace=False)
    distance[missing_idx] = np.nan

    orders = pd.DataFrame({
        "order_id": order_ids,
        "city": city,
        "dark_store_id": store_ids,
        "store_area": store_area,
        "dark_store_cluster": cluster,
        "product_category": category,
        "order_timestamp": order_ts,
        "delivered_timestamp": delivered_ts,
        "order_status": status,
        "distance_km": np.round(distance, 2),
        "items_count": items,
        "basket_value_inr": basket,
        "is_weekend": weekend,
        "is_raining": raining,
        "traffic_level": traffic,
        "picker_shortage": picker_shortage,
        "rider_shortage": rider_shortage,
        "inventory_issue": inventory_issue,
        "picking_time_min": np.round(picking, 2),
        "packing_time_min": np.round(packing, 2),
        "dispatch_wait_min": np.round(dispatch, 2),
        "travel_time_min": np.round(travel, 2),
        "total_delivery_time_min": np.round(total, 2),
        "sla_met_10_min": (total <= 10) & (~cancelled)
    })
    orders.to_csv(OUT / "orders_raw.csv", index=False)

    print(f"Created {OUT / 'orders_raw.csv'} with {len(orders):,} rows.")
    print(f"Created {OUT / 'dark_stores.csv'} with {len(stores):,} rows.")
    print("Reminder: synthetic practice data, not official Blinkit data.")

if __name__ == "__main__":
    main()
