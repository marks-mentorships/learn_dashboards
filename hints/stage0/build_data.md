## Hint 1

The check looks at two things: the database file must exist, and your query must return one row for each status. Read which part failed.

## Hint 2

To count bookings for each status, put `status` in the `SELECT` list next to the count, and group by it. Keep the name `bookings` for the count. If the database is missing, run `python data/build.py` in tab 2.

## Hint 3

```sql
SELECT status, count(*) AS bookings
FROM fct_bookings
GROUP BY status;
```

Save the file, run `python run_sql.py exercises/stage0/build_data.sql` to see three rows, then press `v`.
