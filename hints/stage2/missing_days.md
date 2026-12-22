## Hint 1

The list of days must be the left side of a `LEFT JOIN`. The Hue bookings are the right side.

## Hint 2

A `WHERE` on `city` after the join removes the empty days again. Put the Hue query in its own `WITH` step, called `hue`, with one row for each day that has bookings.

## Hint 3

Add `hue` after `days`, separated by a comma. It holds the query at the bottom of the file, with three changes. Select `created_at` without `AS day`, so the name stays `created_at`. Drop the date filter. Drop the semicolon. Then end with:

```sql
SELECT days.day, coalesce(hue.revenue, 0) AS revenue
FROM days
LEFT JOIN hue ON hue.created_at = days.day;
```
