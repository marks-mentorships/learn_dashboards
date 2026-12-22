## Hint 1

Each column needs its own rule for `status`. One `WHERE` for the whole query is not enough.

## Hint 2

`sum(amount) FILTER (WHERE status = 'paid')` adds up only the paid rows. Use it for the first column. The second column needs a rule that accepts two statuses.

## Hint 3

Keep your `WHERE` on the dates. Write the second column like this, and write the first one the same way with only `'paid'`:

```sql
sum(amount) FILTER (WHERE status IN ('paid', 'pending')) AS sales_revenue
```
