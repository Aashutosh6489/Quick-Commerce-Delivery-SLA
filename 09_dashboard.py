
import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Quick Commerce SLA Dashboard",
    page_icon="🚴",
    layout="wide"
)

# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("orders_cleaned.csv")

    boolean_columns = [
        "sla_met_10_min",
        "is_raining",
        "picker_shortage",
        "rider_shortage",
        "inventory_issue"
    ]

    for col in boolean_columns:
        data[col] = (
            data[col].astype(str).str.lower()
            .map({
                "true": True,
                "false": False,
                "1": True,
                "0": False
            })
        )

    return data


df = load_data()

# -----------------------------------
# HEADER
# -----------------------------------

st.title("🚴 Quick-Commerce Delivery SLA Dashboard")

st.markdown(
    "### Delivery Performance & Root Cause Diagnostics"
)

st.caption(
    "Mumbai and Bengaluru | 10-Minute Delivery SLA Diagnostic"
)

st.divider()

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(df["city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

traffic_options = ["All"] + sorted(
    df["traffic_level"].dropna().unique().tolist()
)

selected_traffic = st.sidebar.selectbox(
    "Traffic Level",
    traffic_options
)

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["city"] == selected_city
    ]

if selected_traffic != "All":
    filtered_df = filtered_df[
        filtered_df["traffic_level"] == selected_traffic
    ]

# -----------------------------------
# KPI CALCULATIONS
# -----------------------------------

total_orders = len(filtered_df)

avg_delivery = filtered_df[
    "total_delivery_time_min"
].mean()

sla_rate = (
    filtered_df["sla_met_10_min"].mean() * 100
)

total_sla_met = int(
    filtered_df["sla_met_10_min"].sum()
)

# -----------------------------------
# KPI CARDS
# -----------------------------------

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Avg Delivery Time",
    f"{avg_delivery:.2f} min"
)

c3.metric(
    "SLA Success Rate",
    f"{sla_rate:.2f}%"
)

c4.metric(
    "SLA Met Orders",
    f"{total_sla_met:,}"
)

st.divider()

# -----------------------------------
# CITY PERFORMANCE
# -----------------------------------

st.subheader("1. City-wise Performance")

city_data = (
    filtered_df.groupby("city")
    .agg(
        total_orders=("order_id", "count"),
        avg_delivery_time=(
            "total_delivery_time_min", "mean"
        ),
        sla_rate=("sla_met_10_min", "mean")
    )
    .reset_index()
)

city_data["sla_rate"] *= 100

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        city_data,
        x="city",
        y="avg_delivery_time",
        color="city",
        title="Average Delivery Time by City",
        labels={
            "city": "City",
            "avg_delivery_time": "Minutes"
        },
        text_auto=".2f"
    )

    st.plotly_chart(fig, width="stretch")

with col2:
    fig = px.bar(
        city_data,
        x="city",
        y="sla_rate",
        color="city",
        title="SLA Success Rate by City",
        text_auto=".2f"
    )

    st.plotly_chart(fig, width="stretch")

st.dataframe(
    city_data.round(2),
    width="stretch",
    hide_index=True
)

st.divider()

# -----------------------------------
# TRAFFIC ANALYSIS
# -----------------------------------

st.subheader("2. Traffic Impact Analysis")

traffic_data = (
    filtered_df.groupby("traffic_level")
    .agg(
        orders=("order_id", "count"),
        avg_delivery=("total_delivery_time_min", "mean"),
        avg_travel=("travel_time_min", "mean")
    )
    .reset_index()
)

traffic_data["traffic_level"] = pd.Categorical(
    traffic_data["traffic_level"],
    categories=["Low", "Medium", "High"],
    ordered=True
)

traffic_data = traffic_data.sort_values("traffic_level")

fig = px.bar(
    traffic_data,
    x="traffic_level",
    y="avg_delivery",
    color="traffic_level",
    text_auto=".2f",
    title="Traffic Level vs Average Delivery Time"
)

st.plotly_chart(fig, width="stretch")

st.dataframe(
    traffic_data.round(2),
    width="stretch",
    hide_index=True
)

st.divider()

# -----------------------------------
# OPERATIONAL BOTTLENECKS
# -----------------------------------

st.subheader("3. Operational Bottleneck Analysis")

factors = [
    ("Rider Shortage", "rider_shortage"),
    ("Picker Shortage", "picker_shortage"),
    ("Rain", "is_raining"),
    ("Inventory Issue", "inventory_issue")
]

impact_results = []

for name, column in factors:

    normal = filtered_df.loc[
        filtered_df[column] == False,
        "total_delivery_time_min"
    ]

    affected = filtered_df.loc[
        filtered_df[column] == True,
        "total_delivery_time_min"
    ]

    if len(normal) > 0 and len(affected) > 0:

        impact_results.append({
            "Factor": name,
            "Normal Orders": len(normal),
            "Affected Orders": len(affected),
            "Normal Delivery": normal.mean(),
            "Affected Delivery": affected.mean(),
            "Additional Delay": (
                affected.mean() - normal.mean()
            )
        })

impact_df = pd.DataFrame(impact_results)

if not impact_df.empty:

    fig = px.bar(
        impact_df,
        x="Factor",
        y="Additional Delay",
        color="Factor",
        text_auto=".2f",
        title="Additional Delivery Delay by Operational Factor"
    )

    st.plotly_chart(fig, width="stretch")

    st.dataframe(
        impact_df.round(2),
        width="stretch",
        hide_index=True
    )

st.divider()

# -----------------------------------
# DELIVERY TIME BREAKDOWN
# -----------------------------------

st.subheader("4. Delivery Time Breakdown")

components = [
    "picking_time_min",
    "packing_time_min",
    "dispatch_wait_min",
    "travel_time_min"
]

component_data = pd.DataFrame({
    "Component": [
        "Picking",
        "Packing",
        "Dispatch Waiting",
        "Travel"
    ],
    "Average Minutes": [
        filtered_df[col].mean()
        for col in components
    ]
})

fig = px.pie(
    component_data,
    names="Component",
    values="Average Minutes",
    title="Average Delivery Time Distribution",
    hole=0.4
)

st.plotly_chart(fig, width="stretch")

# -----------------------------------
# BUSINESS RECOMMENDATIONS
# -----------------------------------

st.divider()

st.subheader("5. Business Recommendations")

st.markdown("""
**1. Traffic Optimization**
- Use traffic-aware rider routing.
- Optimize dispatch during peak traffic hours.

**2. Rider Availability**
- Forecast rider demand.
- Maintain sufficient rider availability during peak periods.

**3. Picker Productivity**
- Optimize picker allocation.
- Improve staffing during high-demand periods.

**4. Inventory Management**
- Improve inventory synchronization.
- Reduce stock-related order delays.

**5. Rain Contingency**
- Apply weather-aware delivery planning.
- Adjust delivery capacity during rainy conditions.
""")

# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Quick-Commerce Delivery SLA Diagnostic | "
    "Python | Pandas | Streamlit | Plotly | SQLite"
)

st.success("Dashboard loaded successfully!")