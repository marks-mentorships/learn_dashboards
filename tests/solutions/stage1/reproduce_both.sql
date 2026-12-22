SELECT
    sum(amount) FILTER (WHERE status = 'paid') AS marketing_revenue,
    sum(amount) FILTER (WHERE status IN ('paid', 'pending')) AS sales_revenue
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31';
