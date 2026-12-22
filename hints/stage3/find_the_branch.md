## Hint 1

Work out the change in percent for each branch: (February - January) / January. One of them stands out. You need visits, paid bookings and paid revenue for each of the two months. Put your queries in `scratch.sql` and run `python run_sql.py scratch.sql`.

## Hint 2

To split the branch, group visits and paid bookings by month and by `channel`. In a query with two `WITH` steps, add `channel` to both `SELECT`s, both `GROUP BY`s and the join: `USING (month, channel)`.

## Hint 3

The branch is `conversion`. By channel, direct, partner and search barely move. Social falls from 0.0326 to less than half of that. Compute the February value yourself:

```sql
WITH traffic AS (
    SELECT month(visit_date) AS month, channel, sum(visits) AS visits
    FROM fct_visits
    WHERE year(visit_date) = 2026 AND month(visit_date) IN (1, 2)
    GROUP BY month, channel
),
sales AS (
    SELECT month(created_at) AS month, channel, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND year(created_at) = 2026 AND month(created_at) IN (1, 2)
    GROUP BY month, channel
)
SELECT channel, month, round(bookings / visits, 4) AS conversion
FROM traffic
JOIN sales USING (month, channel)
ORDER BY channel, month;
```

Then fill in `exercises/stage3/find_the_branch.yml`:

```yaml
branch: conversion
channel: social
january_value: 0.0326
february_value: # the social row for month 2
```
