CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT created_at AS day, city, sum(amount) AS revenue
FROM fct_bookings JOIN dim_listings USING (listing_id)
WHERE status <> 'cancelled' GROUP BY day, city;
