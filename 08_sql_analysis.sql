
-- 1. Overall City Performance

SELECT
    city,
    COUNT(*) AS total_orders,
    ROUND(AVG(total_delivery_time_min), 2) AS avg_delivery_time,
    ROUND(
        AVG(CASE WHEN sla_met_10_min = 1
            THEN 1.0 ELSE 0.0 END) * 100, 2
    ) AS sla_success_rate
FROM orders
GROUP BY city
ORDER BY avg_delivery_time DESC;


-- 2. Traffic Impact by City

SELECT
    city,
    traffic_level,
    COUNT(*) AS total_orders,
    ROUND(AVG(total_delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(travel_time_min), 2) AS avg_travel_time
FROM orders
GROUP BY city, traffic_level
ORDER BY city, avg_delivery_time DESC;


-- 3. Operational Shortage Analysis

SELECT
    city,
    picker_shortage,
    rider_shortage,
    COUNT(*) AS total_orders,
    ROUND(AVG(total_delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(picking_time_min), 2) AS avg_picking_time,
    ROUND(AVG(dispatch_wait_min), 2) AS avg_dispatch_wait
FROM orders
GROUP BY city, picker_shortage, rider_shortage
ORDER BY avg_delivery_time DESC;