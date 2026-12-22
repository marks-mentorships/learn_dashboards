## Hint 1

Do it in two steps. First make one row for each month in a `WITH` query. Then compare each row with the one before it.

## Hint 2

`lag(revenue) OVER (ORDER BY month)` is the revenue of the month before. The change is the difference divided by that earlier value, times 100.

## Hint 3

Move the current query into `WITH monthly AS (...)`. Then select `month` and `revenue` from `monthly`, plus these two columns, and order by `month`:

```sql
lag(revenue) OVER (ORDER BY month) AS previous,
100.0 * (revenue - lag(revenue) OVER (ORDER BY month)) / lag(revenue) OVER (ORDER BY month) AS change_pct
```
