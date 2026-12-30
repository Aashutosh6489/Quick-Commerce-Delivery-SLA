
# Quick-Commerce Delivery SLA Diagnostic

## Project Links

- **GitHub Repository:** https://github.com/Aashutosh6489/Quick-Commerce-Delivery-SLA
- **Live Interactive Dashboard:** https://quick-commerce-delivery-sla-kenybrxqlwfbgxb32pkdyk.streamlit.app/

---

## Project Overview

This project analyzes quick-commerce delivery performance across Mumbai and Bengaluru to identify the major operational bottlenecks affecting the 10-minute delivery SLA.

The analysis focuses on picking time, packing time, dispatch waiting time, travel time, traffic conditions, weather, and operational staff shortages.

**Dataset Disclaimer:** This project uses a synthetic dataset created for analytical and educational purposes. It is not official Blinkit data.

## Business Objectives

- Evaluate overall 10-minute SLA performance.
- Identify the top three delivery bottlenecks.
- Compare delivery performance across Mumbai and Bengaluru.
- Analyze the impact of traffic, rain, picker shortage, rider shortage, and inventory issues.
- Validate findings using statistical tests and confidence intervals.
- Present insights through an interactive Python dashboard.

## Key Findings

| Metric | Result |
|---|---:|
| Total Orders Analyzed | 4,878 |
| Average Delivery Time | 20.29 minutes |
| SLA Success Rate | 2.44% |
| SLA-Met Orders | 119 |

### Average Delivery Component Time

| Component | Average Time |
|---|---:|
| Travel Time | 10.04 min |
| Picking Time | 4.77 min |
| Dispatch Wait | 3.34 min |
| Packing Time | 2.15 min |

### Top Three Operational Bottlenecks

1. **High Traffic:** Associated with an additional 5.06 minutes in average delivery time compared with low traffic.
2. **Rider Shortage:** Associated with an additional 4.29 minutes.
3. **Picker Shortage:** Associated with an additional 4.03 minutes.

These are observational group comparisons, not proof of causation. Operational factors may overlap.

## Statistical Validation

The analysis uses hypothesis testing and 95% confidence intervals.

| Factor | Delivery Time Difference | 95% Confidence Interval |
|---|---:|---:|
| Traffic | 5.06 min | 4.61–5.52 |
| Rider Shortage | 4.29 min | 3.79–4.78 |
| Picker Shortage | 4.03 min | 3.44–4.62 |
| Rain | 3.35 min | 2.92–3.79 |
| Inventory Issue | 2.42 min | 1.74–3.09 |

## Technology Stack

- Python
- Pandas
- NumPy
- SciPy
- SQLite
- SQL
- Streamlit
- Plotly
- Git & GitHub

## Project Structure

```text
Quick-Commerce-Delivery-SLA/
├── make_data.py
├── 01_eda.py
├── 02_data_cleaning.py
├── 03_bottleneck_analysis.py
├── 04_root_cause_analysis.py
├── 05_city_root_cause.py
├── 06_statistical_validation.py
├── 07_confidence_intervals.py
├── 08_sql_analysis.sql
├── 08_run_sql.py
├── 09_dashboard.py
├── orders_raw.csv
├── orders_cleaned.csv
├── dark_stores.csv
├── bottleneck_analysis.csv
├── city_bottleneck_analysis.csv
├── delivery_sla.db
├── requirements.txt
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Aashutosh6489/Quick-Commerce-Delivery-SLA.git
cd Quick-Commerce-Delivery-SLA
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the dashboard

```bash
python -m streamlit run 09_dashboard.py
```

### 4. Run SQL analysis

```bash
python 08_run_sql.py
```

## Business Recommendations

- Introduce traffic-aware routing and dynamic delivery allocation.
- Improve rider availability during peak hours.
- Optimize picker staffing based on order volume.
- Improve inventory synchronization to reduce picking delays.
- Develop contingency plans for rainy conditions.

## Conclusion

The analysis indicates that travel time is the largest average delivery-time component, while high traffic, rider shortage, and picker shortage show the strongest marginal associations with delivery delays.

Improving routing efficiency and workforce allocation may help improve delivery performance. Further controlled analysis would be required to estimate the causal impact of each intervention.

## Limitations

- The dataset is synthetic and does not represent actual Blinkit operations.
- Findings represent observational associations, not confirmed causal relationships.
- Results are limited to the simulated Mumbai and Bengaluru dataset.

## Author

**Aashutosh Kumar**

B.Tech – Computer Science & Information Technology

GitHub: https://github.com/Aashutosh6489