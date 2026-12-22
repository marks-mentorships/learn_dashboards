WITH paid AS (
    SELECT created_at, channel, count(*) AS n FROM fct_bookings WHERE status = 'paid' GROUP BY ALL
)
SELECT v.visit_date, v.channel, v.visits, coalesce(n, 0) AS paid_bookings, coalesce(n, 0) / v.visits AS conversion
FROM fct_visits AS v LEFT JOIN paid AS p ON p.created_at = v.visit_date AND p.channel = v.channel
WHERE v.visit_date BETWEEN DATE '2026-03-02' AND DATE '2026-03-08';
