SELECT
    status,
    sum(amount) AS amount,
    status = 'paid' AS in_marketing,
    status IN ('paid', 'pending') AS in_sales
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status;
