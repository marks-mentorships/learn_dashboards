-- Return paid revenue for each month in the data (15 rows, oldest first), with the columns:
--   month            the first day of the month
--   revenue          paid revenue
--   previous         paid revenue of the month before (NULL for the first month)
--   change_pct       the change in percent, for example 17.6 (NULL for the first month)
--
-- Run it:  python run_sql.py exercises/stage2/month_over_month.sql
-- Check it: save, then press v in the course tab.

SELECT
    date_trunc('month', created_at) AS month,
    sum(amount) AS revenue
    -- TODO: previous, with lag(...) OVER (ORDER BY ...)
    -- TODO: change_pct
FROM fct_bookings
WHERE status = 'paid'
GROUP BY month
ORDER BY month;
