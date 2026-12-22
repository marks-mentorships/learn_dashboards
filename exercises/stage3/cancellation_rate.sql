-- Cancellation rate = cancelled bookings / all bookings (paid, pending and cancelled).
-- The team's limit is 8%.
--
-- Return one row for each month in the data (15 rows), with the columns:
--   month, bookings, cancelled, cancellation_rate (a share, such as 0.0722),
--   over_limit (true when the rate is above 0.08)
--
-- Run it:  python run_sql.py exercises/stage3/cancellation_rate.sql
-- Check it: save, then press v in the course tab.

SELECT
    date_trunc('month', created_at) AS month,
    count(*) AS bookings
    -- TODO: cancelled, cancellation_rate, over_limit
FROM fct_bookings
WHERE status = 'paid'  -- TODO: is this the right set of bookings?
GROUP BY month;
