-- Hoa says revenue for March 2026 is 1.20M. Bao says 1.35M.
--
-- Return ONE row with two columns:
--   marketing_revenue   paid bookings only
--   sales_revenue       paid and pending bookings
-- Both are for bookings created from 2026-03-01 to 2026-03-31, both days included.
--
-- Run it:  python run_sql.py exercises/stage1/reproduce_both.sql
-- Check it: save, then press v in the course tab.

SELECT
    sum(amount) AS marketing_revenue,  -- TODO: count paid bookings only
    sum(amount) AS sales_revenue       -- TODO: count paid and pending bookings
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31';
