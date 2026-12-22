# Three kinds of metric

Some numbers can be added up. Some cannot. A query that adds the wrong ones runs without an error and shows a wrong number.

Ask one question about every metric: **may I sum it?**

| Kind | Examples | May you sum it? |
|---|---|---|
| Additive | revenue, bookings, visits | Yes, over days, cities and channels |
| Ratio | average booking value, conversion | No. Divide the totals again |
| Distinct count | active guests | No. Count again |

To run a query from this page, save it in a file, then run `python run_sql.py <file>`.

## Additive metrics

An **additive** metric can be summed. Revenue of three months added together is the revenue of the quarter.

```sql
SELECT strftime(created_at, '%Y-%m') AS month, count(*) AS paid_bookings, sum(amount) AS revenue
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2025-10-01' AND DATE '2025-12-31'
GROUP BY month
ORDER BY month;
```

```
┌─────────┬───────────────┬─────────┐
│  month  │ paid_bookings │ revenue │
│ varchar │     int64     │ int128  │
├─────────┼───────────────┼─────────┤
│ 2025-10 │          2555 │ 1167320 │
│ 2025-11 │          2647 │ 1193310 │
│ 2025-12 │          2761 │ 1232800 │
└─────────┴───────────────┴─────────┘
```

Bookings for the quarter: 2,555 + 2,647 + 2,761 = 7,963. That sum is correct.

## Ratios

A **ratio** is one total divided by another. **Average booking value** (ABV) is paid revenue divided by paid bookings. **Conversion** is paid bookings divided by visits.

You cannot sum a ratio. You also should not average ratios. A plain average gives a small group the same weight as a big one.

This query gets ABV for each city, then averages the cities. It compares that with the total revenue divided by the total bookings.

```sql
WITH by_city AS (
    SELECT city, count(*) AS paid_bookings, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2025-10-01' AND DATE '2025-12-31'
    GROUP BY city
)
SELECT
    round(avg(revenue / paid_bookings), 2) AS average_of_cities,
    round(sum(revenue) / sum(paid_bookings), 2) AS revenue_over_bookings
FROM by_city;
```

```
┌───────────────────┬───────────────────────┐
│ average_of_cities │ revenue_over_bookings │
│      double       │        double         │
├───────────────────┼───────────────────────┤
│            448.01 │                451.27 │
└───────────────────┴───────────────────────┘
```

- `avg(revenue / paid_bookings)` is an **average of averages**. Hue has 134 bookings and Hanoi has 2,639, yet both count once.
- `sum(revenue) / sum(paid_bookings)` divides the totals. This is the ABV.

The rule: keep the top and the bottom of a ratio apart. Sum each one. Divide at the end.

## Distinct counts

An **active guest** is a `user_id` with at least one paid booking in the period. This is a **distinct count**: each guest counts once.

A guest who books in October and in December is in both months. The same guest is only one guest in the quarter.

| Period | Active guests |
|---|---|
| 2025-10 | 1,850 |
| 2025-11 | 1,950 |
| 2025-12 | 1,955 |
| Sum of the three months | 5,755 (wrong for the quarter) |
| Counted over the whole quarter | 3,901 |

The quarter needs its own `count(DISTINCT user_id)` over the bookings:

```sql
SELECT count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2025-10-01' AND DATE '2025-12-31';
```

```
┌────────┐
│ guests │
│ int64  │
├────────┤
│   3901 │
└────────┘
```

## Fan-out

Conversion needs two fact tables. `fct_visits` has one row for each day and channel. `fct_bookings` has one row for each booking. If you join them directly, the visits row is repeated once for each booking. This is called **fan-out**.

![One fct_visits row with 141 visits is joined to two bookings, so the joined table holds 141 twice and sum(visits) gives 282 instead of 141.](../../images/stage2/additive_or_not/01_fan_out.png)

On 2025-12-12, the partner channel had 141 visits and 10 paid bookings:

```sql
SELECT sum(v.visits) AS visits, count(*) AS joined_rows
FROM fct_visits AS v
JOIN fct_bookings AS b ON b.created_at = v.visit_date AND b.channel = v.channel
WHERE b.status = 'paid' AND v.visit_date = DATE '2025-12-12' AND v.channel = 'partner';
```

```
┌────────┬─────────────┐
│ visits │ joined_rows │
│ int128 │    int64    │
├────────┼─────────────┤
│   1410 │          10 │
└────────┴─────────────┘
```

The fix: bring both sides to the same **grain** before the join. Grain means what one row is. Here it is one row for each day and channel.

```sql
WITH paid AS (
    SELECT created_at, channel, count(*) AS paid_bookings
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY created_at, channel
)
SELECT v.visit_date, v.visits, p.paid_bookings
FROM fct_visits AS v
JOIN paid AS p ON p.created_at = v.visit_date AND p.channel = v.channel
WHERE v.visit_date = DATE '2025-12-12' AND v.channel = 'partner';
```

```
┌────────────┬────────┬───────────────┐
│ visit_date │ visits │ paid_bookings │
│    date    │ int64  │     int64     │
├────────────┼────────┼───────────────┤
│ 2025-12-12 │    141 │            10 │
└────────────┴────────┴───────────────┘
```

- `paid` groups the bookings first, so it has at most one row for each day and channel.
- The join now matches one row with one row. `visits` stays 141.
- This day has bookings, so `JOIN` is enough. To keep rows without bookings, start from `fct_visits` and use `LEFT JOIN`.

## Dividing by zero

Some days have no visits. DuckDB does not raise an error when you divide by zero.

```sql
SELECT 1 / 0 AS one_by_zero, 0 / 0 AS zero_by_zero, 1 / nullif(0, 0) AS with_nullif;
```

```
┌─────────────┬──────────────┬─────────────┐
│ one_by_zero │ zero_by_zero │ with_nullif │
│   double    │    double    │   double    │
├─────────────┼──────────────┼─────────────┤
│         inf │          nan │        NULL │
└─────────────┴──────────────┴─────────────┘
```

`inf` means infinity and `nan` means "not a number". Neither belongs on a dashboard.

`nullif(y, 0)` returns `NULL` when `y` is 0, and `y` otherwise. Write `x / nullif(y, 0)`. The result is `NULL`, which means "there is no answer".

## Common mistakes

- Averaging monthly or city averages instead of dividing the totals.
- Adding monthly distinct counts to get a quarter.
- Joining two fact tables before grouping them to the same grain.
- Using an inner join, which drops the rows that have no match.
- Dividing without `nullif` when the bottom can be 0.

The next three exercises practise these. Edit the file the course shows, run it with `python run_sql.py <file>`, then press `v` to check.

Press `n` to move on.
