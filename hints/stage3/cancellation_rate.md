## Hint 1

Read the first lines of the file again: which bookings does the rate divide by? Then check the `WHERE`.

## Hint 2

The denominator needs every booking, so the `WHERE` has to go. Count only the cancelled ones with `count(*) FILTER (WHERE status = 'cancelled')`.

## Hint 3

```sql
SELECT
    date_trunc('month', created_at) AS month,
    count(*) AS bookings,
    count(*) FILTER (WHERE status = 'cancelled') AS cancelled,
    -- cancelled count / count(*)        AS cancellation_rate,
    -- the same division > 0.08          AS over_limit
FROM fct_bookings
GROUP BY month;
```

Replace the two comment lines with real columns. Run it with `python run_sql.py exercises/stage3/cancellation_rate.sql`. You should see 15 rows, in any order.
