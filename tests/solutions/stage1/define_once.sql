CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT
    b.created_at AS day,
    l.city,
    sum(b.amount) AS revenue
FROM fct_bookings AS b
JOIN dim_listings AS l USING (listing_id)
WHERE b.status = 'paid'
GROUP BY day, l.city;
