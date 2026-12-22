-- Hue is the smallest city. On some days nobody books there.
--
-- Return one row for each day of Q1 2026 (90 rows) for Hue, with the columns:
--   day        2026-01-01 to 2026-03-31, no day missing
--   revenue    paid revenue in Hue on that day, 0 when there is none
-- The `days` query already lists every day. Join the bookings to it.
--
-- Run it:  python run_sql.py exercises/stage2/missing_days.sql
-- Check it: save, then press v in the course tab.

WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
)
-- TODO: start from `days`
SELECT created_at AS day, sum(amount) AS revenue
FROM fct_bookings
JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND city = 'Hue' AND created_at >= DATE '2026-01-01'
GROUP BY created_at;
