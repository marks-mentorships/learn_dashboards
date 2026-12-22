# Break a metric into branches

## Why did it move?

Linh asks: "Revenue was 1,333,160 in January and 1,200,000 in March. Why?"

A total cannot answer that. It tells you that revenue fell 10%. It does not tell you what changed inside it.

## The tree

A **metric tree** is a metric split into parts that multiply back to it. For paid revenue:

```
revenue = visits × conversion × average booking value
```

- **visits**: how many visits the site got, from `fct_visits`
- **conversion**: paid bookings divided by visits
- **average booking value**: paid revenue divided by paid bookings

![A metric tree for January to March 2026. Paid revenue fell 10.0 percent. Under it, visits rose 4.9 percent, conversion fell 10.1 percent and is highlighted, and average booking value fell 4.5 percent. Conversion splits into four channels: social fell 11.6 percent, direct 11.0, search 9.9 and partner 8.7.](../../images/stage3/metric_trees/01_revenue_tree.png)

## The parts must multiply back exactly

Write the tree out as divisions:

```
visits × (bookings / visits) × (revenue / bookings)
```

`visits` cancels, then `bookings` cancels. Only `revenue` is left.

This works only when both `bookings` in the formula are the same rows. If one branch counts paid bookings and another counts all bookings, the tree does not multiply back. A filter differs between two branches.

The opposite is not proof. A tree that leaves out the paid filter everywhere still multiplies back. It multiplies back to the wrong revenue. So also compare the top of the tree with the number you already trust.

## Worked example: January to March 2026

Get the visits for the two months. This is `m1.sql`, a scratch file:

```sql
SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits
FROM fct_visits
WHERE month(visit_date) IN (1, 3) AND year(visit_date) = 2026
GROUP BY month
ORDER BY month;
```

```
┌─────────────────────┬────────┐
│        month        │ visits │
│      timestamp      │ int128 │
├─────────────────────┼────────┤
│ 2026-01-01 00:00:00 │  63779 │
│ 2026-03-01 00:00:00 │  66906 │
└─────────────────────┴────────┘
```

Then get paid bookings and paid revenue:

```sql
SELECT date_trunc('month', created_at) AS month, count(*) AS bookings, sum(amount) AS revenue
FROM fct_bookings
WHERE status = 'paid' AND month(created_at) IN (1, 3) AND year(created_at) = 2026
GROUP BY month
ORDER BY month;
```

```
┌─────────────────────┬──────────┬─────────┐
│        month        │ bookings │ revenue │
│      timestamp      │  int64   │ int128  │
├─────────────────────┼──────────┼─────────┤
│ 2026-01-01 00:00:00 │     2947 │ 1333160 │
│ 2026-03-01 00:00:00 │     2779 │ 1200000 │
└─────────────────────┴──────────┴─────────┘
```

Now divide by hand:

| Branch | Calculation | January | March | Change |
|---|---|---|---|---|
| visits | from the first query | 63,779 | 66,906 | +4.9% |
| conversion | bookings / visits | 4.62% | 4.15% | -10.1% |
| average booking value | revenue / bookings | 452.38 | 431.81 | -4.5% |
| revenue | from the second query | 1,333,160 | 1,200,000 | -10.0% |

The table shows rounded values. 63,779 × 0.0462 × 452.38 is about 1,333,000, not exactly 1,333,160. Keep full precision in a query and round only when you show a number.

## Compare percentages

Visits are counts, conversion is a share and average booking value is money. You cannot compare 3,127 visits with 20 dollars. Compare the **relative change** instead:

```
(new - old) / old
```

For visits: (66,906 - 63,779) / 63,779 = +4.9%.

Conversion went from 4.62% to 4.15%. That is 0.47 **percentage points**, and a relative change of -10.1%. Say which one you mean.

The three changes do not add up to the total change, because the branches multiply: 1.049 × 0.899 × 0.955 is about 0.90.

## Walk the tree

1. Compare each branch between the two periods.
2. Follow the one that moved most. Here that is conversion.
3. Split that branch by a **dimension**, a column you can group by, such as channel or city.

Visits have a `channel` but no city, so split conversion by channel:

```sql
WITH traffic AS (
    SELECT channel,
        sum(visits) FILTER (WHERE month(visit_date) = 1) AS jan_visits,
        sum(visits) FILTER (WHERE month(visit_date) = 3) AS mar_visits
    FROM fct_visits
    WHERE year(visit_date) = 2026
    GROUP BY channel
),
sales AS (
    SELECT channel,
        count(*) FILTER (WHERE month(created_at) = 1) AS jan_bookings,
        count(*) FILTER (WHERE month(created_at) = 3) AS mar_bookings
    FROM fct_bookings
    WHERE status = 'paid' AND year(created_at) = 2026
    GROUP BY channel
)
SELECT
    channel,
    round(100 * ((mar_bookings / mar_visits) / (jan_bookings / jan_visits) - 1), 1) AS conversion_change_pct
FROM traffic
JOIN sales USING (channel)
ORDER BY conversion_change_pct;
```

```
┌─────────┬───────────────────────┐
│ channel │ conversion_change_pct │
│ varchar │        double         │
├─────────┼───────────────────────┤
│ social  │                 -11.6 │
│ direct  │                 -11.0 │
│ search  │                  -9.9 │
│ partner │                  -8.7 │
└─────────┴───────────────────────┘
```

All four channels fell by a similar share. No single channel explains this drop. That is a useful answer too: look for a cause that touches every channel.

## What a tree cannot do

A tree shows **where** a number moved. It does not show **why**.

Count the bookings of the same two months by status:

```sql
SELECT date_trunc('month', created_at) AS month, status, count(*) AS bookings
FROM fct_bookings
WHERE month(created_at) IN (1, 3) AND year(created_at) = 2026
GROUP BY month, status
ORDER BY month, status;
```

```
┌─────────────────────┬───────────┬──────────┐
│        month        │  status   │ bookings │
│      timestamp      │  varchar  │  int64   │
├─────────────────────┼───────────┼──────────┤
│ 2026-01-01 00:00:00 │ cancelled │      254 │
│ 2026-01-01 00:00:00 │ paid      │     2947 │
│ 2026-01-01 00:00:00 │ pending   │       72 │
│ 2026-03-01 00:00:00 │ cancelled │      248 │
│ 2026-03-01 00:00:00 │ paid      │     2779 │
│ 2026-03-01 00:00:00 │ pending   │      410 │
└─────────────────────┴───────────┴──────────┘
```

March has 410 pending bookings and January has 72. Paid plus pending bookings per visit went from 4.73% to 4.77%. So "people stopped booking" would be the wrong story. Many March bookings are not paid yet. The tree led you to conversion. You had to check another column to learn more.

## Run a query

Put your SQL in a file and run it from the course folder:

```bash
python run_sql.py scratch.sql
```

Git ignores `scratch.sql`. In the exercises, press `v` to check your answer and `h` for a hint.

## Common mistakes

- Comparing changes in units. 3,127 visits is not "bigger" than 0.47 points of conversion.
- Using one filter for `bookings` and another for `revenue`.
- Trusting a tree because it multiplies back. Check the top number too.
- Averaging the conversion of the four channels to get the total. Divide total bookings by total visits.
- Reading "conversion fell" as the cause. It is the place to look.

Press `n` to move on.
