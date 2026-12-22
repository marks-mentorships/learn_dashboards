-- An active guest is a user_id with at least one paid booking in the period.
--
-- Return four rows with the columns period and guests:
--   2026-01, 2026-02, 2026-03, and 2026-Q1 for the whole quarter.
-- The query below gives the three months. Add the quarter with UNION ALL.
-- Adding up the three months is wrong: a guest who booked in two months would count twice.
--
-- Run it:  python run_sql.py exercises/stage2/active_guests.sql
-- Check it: save, then press v in the course tab.

SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY period;
