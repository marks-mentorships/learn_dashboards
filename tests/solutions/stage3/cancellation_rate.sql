SELECT
    date_trunc('month', created_at) AS month,
    count(*) AS bookings,
    count(*) FILTER (WHERE status = 'cancelled') AS cancelled,
    count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate,
    count(*) FILTER (WHERE status = 'cancelled') / count(*) > 0.08 AS over_limit
FROM fct_bookings
GROUP BY month;
