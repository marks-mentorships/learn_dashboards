# Compare periods fairly

Linh reads "paid revenue: 1,200,000 dollars in March 2026". Is that good? A number alone cannot say. It needs something to compare with.

Two usual choices:

- the month before (**month over month**);
- the same month one year earlier (**year over year**).

## The change

The **change** is the difference divided by the earlier value: `(this - last) / last`. Multiply by 100 to show percent.

| Compare March 2026 (1,200,000) with | Value | Change |
|---|---|---|
| March 2025 | 847,760 | up 41.5% |
| February 2026 | 1,020,600 | up 17.6% |

## lag() reads the row before

`lag(x) OVER (ORDER BY month)` returns `x` from the row before, in month order. Here it runs on paid bookings:

```sql
WITH monthly AS (
    SELECT date_trunc('month', created_at) AS month, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND created_at >= DATE '2025-12-01'
    GROUP BY month
)
SELECT month, bookings, lag(bookings) OVER (ORDER BY month) AS previous
FROM monthly
ORDER BY month;
```

```
┌─────────────────────┬──────────┬──────────┐
│        month        │ bookings │ previous │
│      timestamp      │  int64   │  int64   │
├─────────────────────┼──────────┼──────────┤
│ 2025-12-01 00:00:00 │     2761 │     NULL │
│ 2026-01-01 00:00:00 │     2947 │     2761 │
│ 2026-02-01 00:00:00 │     2268 │     2947 │
│ 2026-03-01 00:00:00 │     2779 │     2268 │
└─────────────────────┴──────────┴──────────┘
```

- `monthly` makes one row for each month.
- `previous` is the bookings of the row above. January's change is (2947 - 2761) / 2761, up 6.7%.
- The first row has no row before it, so `previous` is `NULL`. Its change is `NULL` too, not 0. A change of 0 would claim that nothing moved.
- `date_trunc` on a date returns a timestamp in DuckDB. That is why you see `00:00:00`.

## Fair periods

February 2026 has 28 days. March has 31. Part of the 17.6% is just three more days. Compare revenue per day:

```sql
SELECT
    date_trunc('month', created_at) AS month,
    sum(amount) AS revenue,
    count(DISTINCT created_at) AS days,
    round(sum(amount) / count(DISTINCT created_at)) AS revenue_per_day
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-02-01' AND DATE '2026-03-31'
GROUP BY month
ORDER BY month;
```

```
┌─────────────────────┬─────────┬───────┬─────────────────┐
│        month        │ revenue │ days  │ revenue_per_day │
│      timestamp      │ int128  │ int64 │     double      │
├─────────────────────┼─────────┼───────┼─────────────────┤
│ 2026-02-01 00:00:00 │ 1020600 │    28 │         36450.0 │
│ 2026-03-01 00:00:00 │ 1200000 │    31 │         38710.0 │
└─────────────────────┴─────────┴───────┴─────────────────┘
```

Per day, March is up about 6%, not 17.6%. Here every day has a booking, so `count(DISTINCT created_at)` is the number of days in the month.

The same rule applies to a month that is not finished. Ten days of April are not comparable with all of March.

## Seasons

Many businesses have busy and quiet times of year. Then March is better compared with last March than with February. Year over year compares the same season.

## Days with nothing

`GROUP BY day` makes groups only from rows that exist. A day without bookings gets no row at all. Look at paid bookings from the partner channel:

```sql
SELECT created_at AS day, count(*) AS paid_bookings
FROM fct_bookings
WHERE status = 'paid' AND channel = 'partner' AND created_at BETWEEN DATE '2026-01-04' AND DATE '2026-01-06'
GROUP BY day
ORDER BY day;
```

```
┌────────────┬───────────────┐
│    day     │ paid_bookings │
│    date    │     int64     │
├────────────┼───────────────┤
│ 2026-01-04 │            10 │
│ 2026-01-06 │            10 │
└────────────┴───────────────┘
```

January 5 is missing. A line chart then draws straight from the 4th to the 6th, and the reader never sees the empty day. Hue, the smallest city, has many such days:

![Two line charts of paid revenue in Hue in March 2026. The first has only the 23 days with bookings and its line passes over the other 8. The second has all 31 days and drops to zero 8 times.](../../images/stage2/compare_periods/01_gap_or_zero.png)

The fix has two parts. First, make a list of all days. `generate_series` builds the list and `unnest` turns it into rows. Then `LEFT JOIN` the data to that list.

```sql
WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-04', DATE '2026-01-06', INTERVAL 1 DAY))::DATE AS day
)
SELECT days.day, count(b.booking_id) AS paid_bookings
FROM days
LEFT JOIN fct_bookings AS b
    ON b.created_at = days.day AND b.channel = 'partner' AND b.status = 'paid'
GROUP BY days.day
ORDER BY days.day;
```

```
┌────────────┬───────────────┐
│    day     │ paid_bookings │
│    date    │     int64     │
├────────────┼───────────────┤
│ 2026-01-04 │            10 │
│ 2026-01-05 │             0 │
│ 2026-01-06 │            10 │
└────────────┴───────────────┘
```

- `days` is on the left, so every day stays.
- The filters are in `ON`, not in `WHERE`. A `WHERE b.channel = 'partner'` would remove the empty day again.
- `count(b.booking_id)` counts 0 for a day with no match. A `sum` would give `NULL`; turn it into 0 with `coalesce(x, 0)`.

## Common mistakes

- Showing a number with nothing to compare it with.
- Dividing the change by the new value instead of the earlier one.
- Showing 0% for the first month.
- Comparing a short or unfinished month with a full one.
- Trusting `GROUP BY day` to return every day.

The next two exercises practise these. Run your file with `python run_sql.py <file>`, then press `v` to check.

Press `n` to move on.
