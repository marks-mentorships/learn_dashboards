-- Build the practice database, then count the bookings by status.
--
-- In fct_bookings, each row is one booking. The status column says paid, pending or cancelled.
--
-- 1. Open a second terminal tab in the course folder, with the virtual environment active.
-- 2. Build the database:         python data/build.py
-- 3. Run this file:              python run_sql.py exercises/stage0/build_data.sql
-- 4. Change the query below so that it returns one row for each status,
--    with the columns status and bookings. Run it again, then press v.

SELECT count(*) AS bookings
FROM fct_bookings;
