## Hint 1

The filter is the part Hoa and Bao disagreed on. The team's decision is at the top of the file. The time column is the date the booking was made.

## Hint 2

`filter` holds a SQL condition without the word `WHERE`. `time_column` holds a column name from `fct_bookings`. `description` must name both statuses that are left out.

## Hint 3

```yaml
filter: status = 'paid'
time_column: created_at
owner: An
```

End your description with: "Pending and cancelled bookings are left out."
