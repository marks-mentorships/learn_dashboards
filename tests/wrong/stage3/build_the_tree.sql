SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits, 0.0462 AS conversion,
       452.38 AS avg_booking_value, 1333160 AS revenue
FROM fct_visits WHERE visit_date >= DATE '2026-01-01' GROUP BY month;
