WITH m AS (
    SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
    FROM fct_bookings WHERE status = 'paid' GROUP BY month
)
SELECT month, revenue, lag(revenue) OVER (ORDER BY month) AS previous,
       100.0 * (revenue - previous) / revenue AS change_pct
FROM m ORDER BY month;
