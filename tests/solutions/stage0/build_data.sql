SELECT status, count(*) AS bookings
FROM fct_bookings
GROUP BY status;
