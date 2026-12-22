WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
),
hue AS (
    SELECT created_at, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue'
    GROUP BY created_at
)
SELECT days.day, coalesce(hue.revenue, 0) AS revenue
FROM days
LEFT JOIN hue ON hue.created_at = days.day;
