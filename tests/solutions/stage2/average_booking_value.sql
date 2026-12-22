SELECT
    city,
    count(*) AS paid_bookings,
    sum(amount) AS revenue,
    sum(amount) / count(*) AS avg_booking_value
FROM fct_bookings
JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY city;
