## Hint 1

A comparison such as `status = 'paid'` is itself a value: true or false. You can select it like a column.

## Hint 2

Add a comma after `AS amount`. Then write each comparison and name it with `AS`. Hoa counts one status and Bao counts two.

## Hint 3

Add these two lines to the `SELECT`, after a comma that follows `AS amount`:

```sql
status = 'paid' AS in_marketing,
status IN ('paid', 'pending') AS in_sales
```
