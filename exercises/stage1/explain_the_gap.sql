-- Show Linh where the 0.15M comes from.
--
-- Return one row for each status in March 2026, with four columns:
--   status
--   amount         the sum of amount for that status
--   in_marketing   true when Hoa's rule counts this status (paid)
--   in_sales       true when Bao's rule counts this status (paid, pending)
--
-- Run it:  python run_sql.py exercises/stage1/explain_the_gap.sql
-- Check it: save, then press v in the course tab.

SELECT
    status,
    sum(amount) AS amount
    -- TODO: in_marketing
    -- TODO: in_sales
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status;
