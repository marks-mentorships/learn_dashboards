WITH source AS (
    SELECT created_at AS day, sum(amount) AS source_revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY day
)
SELECT s.day, s.source_revenue, d.revenue AS dashboard_revenue
FROM source AS s
LEFT JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue IS DISTINCT FROM d.revenue;
