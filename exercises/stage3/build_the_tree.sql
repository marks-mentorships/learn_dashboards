-- Return one row for each month of 2026 (January, February, March), with the columns:
--   month               the first day of the month
--   visits              from fct_visits, all channels
--   conversion          paid bookings / visits
--   avg_booking_value   paid revenue / paid bookings
--   revenue             paid revenue
-- visits * conversion * avg_booking_value must equal revenue in every row.
-- Do not round.
--
-- Run it:  python run_sql.py exercises/stage3/build_the_tree.sql
-- Check it: save, then press v in the course tab.

WITH traffic AS (
    SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits
    FROM fct_visits
    WHERE visit_date >= DATE '2026-01-01'
    GROUP BY month
),
sales AS (
    SELECT date_trunc('month', created_at) AS month, count(*) AS bookings, sum(amount) AS revenue
    FROM fct_bookings
    WHERE created_at >= DATE '2026-01-01'  -- TODO: something is missing here
    GROUP BY month
)
SELECT month, visits, revenue  -- TODO: add conversion and avg_booking_value
FROM traffic
JOIN sales USING (month);
