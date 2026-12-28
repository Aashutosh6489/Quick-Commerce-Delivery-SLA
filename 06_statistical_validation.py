
import pandas as pd
from scipy.stats import ttest_ind

# Load cleaned dataset
df = pd.read_csv("orders_cleaned.csv")

print("===== SLA DISTRIBUTION =====")

print(df["sla_met_10_min"].value_counts(dropna=False))

print("\n===== SLA SUCCESS RATE =====")

print(
    df["sla_met_10_min"]
    .mean() * 100
)

print("\n===== STATISTICAL VALIDATION =====")

tests = [
    ("Traffic", "traffic_level", "Low", "High"),
    ("Rider Shortage", "rider_shortage", False, True),
    ("Picker Shortage", "picker_shortage", False, True),
    ("Rain", "is_raining", False, True),
    ("Inventory Issue", "inventory_issue", False, True)
]

for name, column, group_a, group_b in tests:

    x = df.loc[
        df[column] == group_a,
        "total_delivery_time_min"
    ].dropna()

    y = df.loc[
        df[column] == group_b,
        "total_delivery_time_min"
    ].dropna()

    test = ttest_ind(x, y, equal_var=False)

    print("\n", name)
    print("Group A sample:", len(x))
    print("Group B sample:", len(y))
    print("Group A mean:", round(x.mean(), 2))
    print("Group B mean:", round(y.mean(), 2))
    print("Difference:", round(y.mean() - x.mean(), 2))
    print("P-value:", round(test.pvalue, 6))