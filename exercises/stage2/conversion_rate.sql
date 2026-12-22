-- Conversion = paid bookings / visits.
--
-- Return one row for each day and channel from 2026-03-02 (a Monday) to 2026-03-08, 28 rows:
--   visit_date, channel, visits, paid_bookings, conversion
--
-- Two things are wrong below.
-- 1. fct_visits has one row for each day and channel, but many bookings match it, so visits is
--    counted once for each booking. Count the bookings by day and channel first, then join.
-- 2. Partner sites send no traffic on Mondays. That row must still appear, with 0 visits,
--    0 paid bookings and a conversion of NULL.
--
-- Run it:  python run_sql.py exercises/stage2/conversion_rate.sql
-- Check it: save, then press v in the course tab.

SELECT
    v.visit_date,
    v.channel,
    sum(v.visits) AS visits,
    count(*) AS paid_bookings,
    count(*) / sum(v.visits) AS conversion
FROM fct_visits AS v
JOIN fct_bookings AS b ON b.created_at = v.visit_date AND b.channel = v.channel
WHERE b.status = 'paid'
  AND v.visit_date BETWEEN DATE '2026-03-02' AND DATE '2026-03-08'
GROUP BY v.visit_date, v.channel;
