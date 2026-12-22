-- Give both dashboards one place to read revenue from.
--
-- Create the view metric_daily_revenue with one row for each day and city, and three columns:
--   day        the booking date
--   city       from dim_listings
--   revenue    paid revenue
-- A day and city without paid bookings has no row.
--
-- Run this file, then look at the view with a SELECT of your own.

CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT
    created_at AS day,
    sum(amount) AS revenue   -- TODO: paid bookings only, and one row for each city too
FROM fct_bookings
GROUP BY day;
