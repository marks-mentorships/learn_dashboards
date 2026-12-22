## Hint 1

The quarter needs its own count over all three months of bookings. It cannot come from the monthly counts.

## Hint 2

Write a second `SELECT` with the same `WHERE` and no `GROUP BY`. Its first column is the text `'2026-Q1'`.

## Hint 3

Remove the semicolon after the first query. Add `UNION ALL` under it, then a second query:

```sql
SELECT '2026-Q1' AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE ...;
```

The `WHERE` line is the same as in the first query. Only the last query ends with a semicolon.
