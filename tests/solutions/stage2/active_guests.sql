SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY period
UNION ALL
SELECT '2026-Q1' AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31';
