SELECT date_trunc('month', created_at) AS month, count(*) AS bookings,
       count(*) FILTER (WHERE status = 'cancelled') AS cancelled,
       cancelled / count(*) FILTER (WHERE status = 'paid') AS cancellation_rate,
       cancellation_rate > 0.08 AS over_limit
FROM fct_bookings GROUP BY month;
