WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
)
SELECT days.day, coalesce(sum(amount), 0) AS revenue
FROM days
LEFT JOIN fct_bookings AS b ON b.created_at = days.day
LEFT JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND city = 'Hue'
GROUP BY days.day;
