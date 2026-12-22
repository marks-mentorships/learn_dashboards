## Hint 1

Which bookings count as revenue? The team already agreed on that in Stage 1. Look at the filter in the `sales` step.

## Hint 2

Both ratios come from columns you already have: `bookings`, `visits` and `revenue`. Divide in the last `SELECT`, and give each result the name from the comment with `AS`. Do not round.

## Hint 3

Change the filter in `sales`:

```sql
WHERE status = 'paid' AND created_at >= DATE '2026-01-01'
```

Then use this as the last `SELECT`:

```sql
SELECT month, visits,
       bookings / visits AS conversion,
       revenue / bookings AS avg_booking_value,
       revenue
FROM traffic
JOIN sales USING (month);
```

Run it with `python run_sql.py exercises/stage3/build_the_tree.sql`. You should see three rows.
