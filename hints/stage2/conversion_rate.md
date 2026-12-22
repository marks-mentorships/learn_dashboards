## Hint 1

Fix the grain before you join. Make a small table of paid bookings with one row for each day and channel.

## Hint 2

Put that small table in a `WITH` query called `paid`. Start from `fct_visits` and `LEFT JOIN` to `paid`, so a row without bookings stays. `coalesce(x, 0)` turns the missing count into 0. `nullif(y, 0)` protects the division.

## Hint 3

`paid` selects `created_at`, `channel` and `count(*) AS paid_bookings` from `fct_bookings`, keeps paid rows and groups by `created_at, channel`. The join matches `p.created_at` with `v.visit_date` and `p.channel` with `v.channel`. Remove the outer `GROUP BY` and `sum`. The last two columns are:

```sql
coalesce(p.paid_bookings, 0) AS paid_bookings,
coalesce(p.paid_bookings, 0) / nullif(v.visits, 0) AS conversion
```

Filter only `v.visit_date` in the outer `WHERE`.
