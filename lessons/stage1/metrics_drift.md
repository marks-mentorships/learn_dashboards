# Two dashboards, two revenues

## The meeting

Hoa leads marketing. Her dashboard says revenue for March 2026 is 1.20M.

Bao leads sales. His dashboard says 1.35M.

Linh, the founder, asks: "Which one is right?" An has to answer, and you help An.

![Two dashboards show 1.20M and 1.35M for March 2026. Below them, one bar is split into paid 1.20M and pending 0.15M. Hoa counts paid only. Bao counts paid and pending.](../../images/stage1/metrics_drift/01_two_dashboards.png)

## Read both queries

Do not guess. Open the query behind each dashboard. Here they are for January 2026. The rules are the same, and the gap is smaller.

Hoa:

```sql
SELECT sum(amount) AS revenue
FROM fct_bookings
WHERE status = 'paid'
  AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
```

```
┌─────────┐
│ revenue │
│ int128  │
├─────────┤
│ 1333160 │
└─────────┘
```

Bao:

```sql
SELECT sum(amount) AS revenue
FROM fct_bookings
WHERE status IN ('paid', 'pending')
  AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
```

```
┌─────────┐
│ revenue │
│ int128  │
├─────────┤
│ 1366490 │
└─────────┘
```

Only one line differs:

- `status = 'paid'` counts bookings where the money arrived.
- `status IN ('paid', 'pending')` also counts bookings that still wait for payment.

To try a query yourself, save it in a file named `scratch.sql` in the course folder. Git ignores that file. Then run:

```bash
python run_sql.py scratch.sql
```

## Nobody is wrong

Both queries run and both add correctly. Hoa and Bao defined "revenue" differently.

When two teams use one name for a metric but compute it in different ways, that is **metric drift**.

In March the gap is the pending amount: 1.35M minus 1.20M is 0.15M.

## Reconcile first

To **reconcile** two numbers is to list the rows that explain the difference. Do this before anyone argues about which total to use.

List every status, its amount, and then note who counts it. For January:

```sql
SELECT status, count(*) AS bookings, sum(amount) AS amount
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
GROUP BY status
ORDER BY amount DESC;
```

```
┌───────────┬──────────┬─────────┐
│  status   │ bookings │ amount  │
│  varchar  │  int64   │ int128  │
├───────────┼──────────┼─────────┤
│ paid      │     2947 │ 1333160 │
│ cancelled │      254 │  114130 │
│ pending   │       72 │   33330 │
└───────────┴──────────┴─────────┘
```

| status | amount | Hoa counts it | Bao counts it |
|---|---|---|---|
| paid | 1,333,160 | yes | yes |
| pending | 33,330 | no | yes |
| cancelled | 114,130 | no | no |

1,333,160 plus 33,330 is 1,366,490. The gap is fully explained.

## Two totals in one row

A `WHERE` clause filters the whole query. `FILTER (WHERE ...)` filters one aggregate only, so each column can have its own rule.

```sql
SELECT
    sum(amount) FILTER (WHERE status = 'paid') AS paid_amount,
    sum(amount) FILTER (WHERE status = 'cancelled') AS cancelled_amount
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
```

```
┌─────────────┬──────────────────┐
│ paid_amount │ cancelled_amount │
│   int128    │      int128      │
├─────────────┼──────────────────┤
│     1333160 │           114130 │
└─────────────┴──────────────────┘
```

- `WHERE` keeps January for both columns.
- Each `FILTER` picks the rows that its own `sum` adds.

## Common mistakes

- **Asking who is wrong.** Ask what each query counts.
- **Comparing totals without the queries.** A gap has a cause in the rows. Find it.
- **Putting a status rule in `WHERE` when you need two totals.** The rows are gone before either `sum` sees them.
- **Forgetting cancelled bookings.** A plain `sum(amount)` counts them too.

## Run your work

The two exercises next are `.sql` files. Run one with `python run_sql.py <file>`, for example `python run_sql.py exercises/stage1/explain_the_gap.sql`. Compare the output with the comment at the top of the file. Then check it from the course menu.

Press `n` to move on.
