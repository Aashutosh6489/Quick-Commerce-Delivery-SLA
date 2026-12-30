
# Business Recommendation Report
## Quick-Commerce Delivery SLA Diagnostic

### 1. Executive Summary

This project analyzes 4,878 simulated quick-commerce orders across Mumbai and Bengaluru to identify operational factors affecting the 10-minute delivery SLA.

The overall average delivery time is 20.29 minutes, with an SLA success rate of 2.44%.

The analysis identifies traffic congestion, rider shortages, and picker shortages as major factors associated with delivery delays.

### 2. Business Problem

Quick-commerce businesses aim to deliver customer orders within a short delivery window.

However, operational challenges such as traffic congestion, workforce shortages, adverse weather, and inventory issues can affect delivery performance.

The objective is to identify these bottlenecks and recommend data-driven operational improvements.

### 3. Overall Performance

| Metric | Result |
|---|---:|
| Total Orders | 4,878 |
| Average Delivery Time | 20.29 minutes |
| SLA Target | 10 minutes |
| SLA Success Rate | 2.44% |
| SLA-Met Orders | 119 |

### 4. City-wise Performance

| Metric | Bengaluru | Mumbai |
|---|---:|---:|
| Total Orders | 2,281 | 2,597 |
| Average Delivery Time | 20.28 min | 20.30 min |
| High Traffic | 23.04 min | 23.22 min |
| Rainy Conditions | 23.40 min | 22.67 min |
| Picker Shortage | 23.96 min | 23.91 min |
| Rider Shortage | 24.19 min | 23.87 min |

Both cities demonstrate similar overall delivery performance, although specific operational challenges differ.

### 5. Key Root Cause Findings

**A. Traffic Congestion**

High traffic is associated with approximately 5 minutes of additional delivery time compared with low traffic.

Recommendation:
- Introduce traffic-aware route planning.
- Monitor congestion during peak hours.
- Improve rider allocation across delivery zones.

**B. Rider Shortage**

Rider shortages are associated with:
- Bengaluru: 24.19 minutes average delivery time.
- Mumbai: 23.87 minutes average delivery time.

Dispatch waiting time increases to approximately 7 minutes in both cities.

Recommendation:
- Forecast rider demand using historical order volumes.
- Maintain adequate rider availability during peak hours.
- Improve dispatch allocation.

**C. Picker Shortage**

Picker shortages are associated with:
- Bengaluru: 23.96 minutes average delivery time.
- Mumbai: 23.91 minutes average delivery time.

Picking time increases to 8.08 minutes in Bengaluru and 8.33 minutes in Mumbai.

Recommendation:
- Optimize picker staffing.
- Introduce workload-based staff allocation.
- Monitor order picking efficiency.

**D. Rain and Weather Conditions**

Average delivery time during rainy conditions:
- Bengaluru: 23.40 minutes.
- Mumbai: 22.67 minutes.

Recommendation:
- Introduce weather-aware delivery planning.
- Adjust operational capacity during adverse weather.
- Monitor delivery routes affected by rainfall.

**E. Inventory Issues**

Inventory issues are associated with increased picking time in both cities.

Recommendation:
- Improve inventory synchronization.
- Monitor stock availability.
- Reduce order delays caused by unavailable products.

### 6. Statistical Validation

The analysis uses hypothesis testing and 95% confidence intervals to assess delivery-time differences.

| Factor | Difference | 95% Confidence Interval |
|---|---:|---:|
| Traffic | 5.06 min | 4.61–5.52 |
| Rider Shortage | 4.29 min | 3.79–4.78 |
| Picker Shortage | 4.03 min | 3.44–4.62 |
| Rain | 3.35 min | 2.92–3.79 |
| Inventory Issue | 2.42 min | 1.74–3.09 |

These results indicate statistically supported associations, not necessarily causal effects.

### 7. Recommended Action Plan

| Priority | Recommended Action | Objective |
|---|---|---|
| High | Traffic-aware routing | Reduce travel delays |
| High | Rider workforce planning | Reduce dispatch waiting |
| High | Picker workforce optimization | Reduce picking delays |
| Medium | Inventory synchronization | Reduce inventory-related delays |
| Medium | Weather-aware planning | Improve rainy-day operations |

### 8. Limitations

- The dataset is synthetic and is not official Blinkit operational data.
- Analysis is limited to simulated orders from Mumbai and Bengaluru.
- Observational comparisons do not establish causation.
- Multiple operational factors may overlap.
- Recommendations require real-world testing before implementation.

### 9. Final Business Decision Memo

The analysis indicates that travel time is the largest average delivery-time component, while traffic congestion and workforce shortages are major operational factors associated with delayed deliveries.

Management should prioritize traffic-aware routing, rider availability, and picker workforce optimization.

Further controlled experiments using real operational data should be conducted to measure the actual impact of these interventions.

### 10. Conclusion

This project demonstrates how Python, SQL, statistical analysis, and interactive visualization can be combined to investigate operational performance.

The findings provide a structured basis for identifying bottlenecks and developing data-driven operational recommendations.

---

**Prepared by:** Aashutosh Kumar  
**Project:** Quick-Commerce Delivery SLA Diagnostic  
**Tools:** Python, Pandas, NumPy, SciPy, SQL, SQLite, Streamlit, Plotly