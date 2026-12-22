WITH traffic AS (
    SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits
    FROM fct_visits
    WHERE visit_date >= DATE '2026-01-01'
    GROUP BY month
),
sales AS (
    SELECT date_trunc('month', created_at) AS month, count(*) AS bookings, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at >= DATE '2026-01-01'
    GROUP BY month
)
SELECT
    month,
    visits,
    bookings / visits AS conversion,
    revenue / bookings AS avg_booking_value,
    revenue
FROM traffic
JOIN sales USING (month);
