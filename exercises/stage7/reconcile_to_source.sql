-- Every night, the dashboard saves its daily paid revenue in dash_daily_revenue (day, revenue).
-- Linh found a day that looks too high. Find every wrong day in Q1 2026.
--
-- Return one row for each day where the two numbers differ, with the columns:
--   day
--   source_revenue      paid revenue from fct_bookings
--   dashboard_revenue   revenue from dash_daily_revenue, NULL when the day is missing there
-- A correct dashboard would give no rows at all. This one gives three.
--
-- Run it:  python run_sql.py exercises/stage7/reconcile_to_source.sql
-- Check it: save, then press v in the course tab.

WITH source AS (
    SELECT created_at AS day, sum(amount) AS source_revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY day
)
SELECT s.day, s.source_revenue, d.revenue AS dashboard_revenue
FROM source AS s
JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue <> d.revenue;
