## Hint 1

You need two changes: a join to get the city, and a filter for the paid rule. The filter belongs inside the view, so nobody has to remember it.

## Hint 2

`city` is in `dim_listings`. Both tables have `listing_id`. Add `city` to both the `SELECT` and the `GROUP BY`.

## Hint 3

Add `city` to the `SELECT`. Then replace the `GROUP BY day;` line with these lines:

```sql
JOIN dim_listings USING (listing_id)
WHERE status = 'paid'
GROUP BY day, city;
```

Then run `python run_sql.py exercises/stage1/define_once.sql`.
