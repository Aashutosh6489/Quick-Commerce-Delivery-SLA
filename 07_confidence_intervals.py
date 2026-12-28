
import pandas as pd
import numpy as np
from scipy.stats import ttest_ind, t

df = pd.read_csv("orders_cleaned.csv")

tests = [
    ("Traffic", "traffic_level", "Low", "High"),
    ("Rider Shortage", "rider_shortage", False, True),
    ("Picker Shortage", "picker_shortage", False, True),
    ("Rain", "is_raining", False, True),
    ("Inventory Issue", "inventory_issue", False, True)
]

print("===== 95% CONFIDENCE INTERVAL ANALYSIS =====")

for name, column, group_a, group_b in tests:

    x = df.loc[
        df[column] == group_a,
        "total_delivery_time_min"
    ].dropna()

    y = df.loc[
        df[column] == group_b,
        "total_delivery_time_min"
    ].dropna()

    difference = y.mean() - x.mean()

    se_x = x.var(ddof=1) / len(x)
    se_y = y.var(ddof=1) / len(y)

    se = np.sqrt(se_x + se_y)

    df_welch = (se_x + se_y) ** 2 / (
        (se_x ** 2 / (len(x) - 1)) +
        (se_y ** 2 / (len(y) - 1))
    )

    critical_value = t.ppf(0.975, df_welch)

    lower = difference - critical_value * se
    upper = difference + critical_value * se

    result = ttest_ind(x, y, equal_var=False)

    print(f"\n{name}")
    print(f"Mean Difference: {difference:.2f} min")
    print(f"95% CI: [{lower:.2f}, {upper:.2f}]")
    print(f"P-value: {result.pvalue:.3e}")

print("\nConfidence interval analysis completed!")