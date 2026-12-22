-- Average booking value (ABV) = paid revenue / paid bookings.
--
-- Return one row for each city for Q1 2026 (January to March), with the columns:
--   city, paid_bookings, revenue, avg_booking_value
-- The query below averages three monthly averages. A quiet month then weighs as much as a
-- busy one. Rewrite it so that avg_booking_value is the quarter's revenue / the quarter's bookings.
--
-- Run it:  python run_sql.py exercises/stage2/average_booking_value.sql
-- Check it: save, then press v in the course tab.

WITH monthly AS (
    SELECT
        city,
        date_trunc('month', created_at) AS month,
        count(*) AS paid_bookings,
        sum(amount) AS revenue,
        sum(amount) / count(*) AS avg_booking_value
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY city, month
)
SELECT
    city,
    sum(paid_bookings) AS paid_bookings,
    sum(revenue) AS revenue,
    avg(avg_booking_value) AS avg_booking_value  -- TODO: this is an average of averages
FROM monthly
GROUP BY city;
