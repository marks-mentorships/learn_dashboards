## Hint 1

For each way the function could be broken, ask which rows would make it give a different answer. Those rows belong in your table.

Check this file through the course. Plain `pytest` stops with `fixture 'paid_revenue' not found`.

## Hint 2

Use amounts that cannot be mixed up, such as 100, 20 and 3. For the edges, add a paid booking on the first day, one on the last day, and one just outside on each side.

## Hint 3

For the rule, add a pending row and a cancelled row and still expect 100. For the edges, these two rows must give 120 for March. For the empty case, ask for April when the table only has March.

```python
def test_first_and_last_day(paid_revenue):
    con = make_bookings([("2026-03-01", "paid", 100), ("2026-03-31", "paid", 20)])
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 120


def test_empty_period(paid_revenue):
    con = make_bookings([("2026-03-10", "paid", 100)])
    assert paid_revenue(con, "2026-04-01", "2026-04-30") == 0
```
