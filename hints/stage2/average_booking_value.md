## Hint 1

The totals for bookings and revenue are already right. Only the last column mixes levels: it averages three monthly averages.

## Hint 2

Average booking value for the quarter is the quarter's revenue divided by the quarter's bookings. The outer `SELECT` already computes both totals.

## Hint 3

Replace the last column with this line:

```sql
sum(revenue) / sum(paid_bookings) AS avg_booking_value
```

Then run `python run_sql.py exercises/stage2/average_booking_value.sql`. You should see six rows.
