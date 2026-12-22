## Hint 1

Run the file first: `python run_sql.py exercises/stage7/reconcile_to_source.sql`. It finds two days, but there are three. The third is not in `dash_daily_revenue` at all, so the join throws it away.

## Hint 2

A `LEFT JOIN` keeps that day, but then `d.revenue` is `NULL`, and `<>` with `NULL` is never true. You need to change the comparison too.

## Hint 3

Change the last lines of the query. Keep the `WITH source` part and the `SELECT` list.

```sql
FROM source AS s
LEFT JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue IS DISTINCT FROM d.revenue;
```
