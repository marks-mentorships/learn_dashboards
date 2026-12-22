# How dashboards break

## Silent failures

A crashed page is easy to notice. Someone sees the error and tells you.

A **silent failure** is worse. The page loads, the chart looks normal and the number is wrong. No error message appears. Linh makes decisions with that number until somebody happens to check it.

## Four causes

| Cause | What happens | What you see |
|---|---|---|
| A join fans out | One booking matches two rows in the other table, so its amount is added twice | A number that is too high |
| A load never ran | The nightly job skipped a day | A day with no value |
| A definition changed in one place | One query starts to count pending bookings, the others do not | Two numbers that disagree |
| An edge date is dropped | `<` is written where `<=` was meant | The last day is missing |

None of these raises an error. SQL does exactly what you wrote.

## Test the metric on a tiny table

A **test** is code that runs your code and compares the result with the answer you expect.

You cannot add up 38,305 bookings in your head, so you do not know what the right answer is. You can add up five rows. Make a tiny table, write down the answer by hand, then ask the query for its answer.

![Five bookings with statuses paid, paid, pending, cancelled and paid. With the rule status = 'paid' the query gives 3, the same as the count by hand, marked with a check. With the broken rule status <> 'cancelled' the same five rows give 4, marked with a cross.](../../images/stage7/how_dashboards_break/01_tiny_table.png)

Three to five rows are enough. Each row is there for a reason.

## Worked example: a test for paid bookings

The metric is **paid bookings**, a count. The table has three rows: two paid and one cancelled. The expected answer is 2.

Save this as `test_count.py` in the course folder:

```python
import duckdb


def paid_bookings(con):
    return con.execute("SELECT count(*) FROM fct_bookings WHERE status = 'paid'").fetchone()[0]


def test_paid_bookings():
    con = duckdb.connect()
    con.execute("CREATE TABLE fct_bookings (booking_id INTEGER, status VARCHAR)")
    con.execute("INSERT INTO fct_bookings VALUES (1, 'paid'), (2, 'paid'), (3, 'cancelled')")
    assert paid_bookings(con) == 2
```

- `duckdb.connect()` with no file name makes an empty database in memory. Your real data is not touched.
- `paid_bookings` is the code under test.
- `assert` stops the test with an error when the condition is false.
- pytest runs every function whose name starts with `test_`.

Run it:

```bash
python -m pytest -q test_count.py
```

```
.                                                                        [100%]
1 passed in 0.06s
```

The dot is one passing test. Your time will differ.

## A test is good if it fails for a broken version

A passing test proves little on its own. A test with no `assert` also passes. So break the code on purpose and look. Change the rule in `paid_bookings` to this:

```python
WHERE status <> 'pending'
```

Run the test again. These are the important lines:

```
>       assert paid_bookings(con) == 2
E       assert 3 == 2
...
1 failed in 0.07s
```

The broken rule counted the cancelled booking. The test noticed, so it is worth keeping. Put the rule back.

Notice what this table cannot catch. It has no pending row. A rule that counts paid and pending bookings would still give 2 and pass.

## What to test

- **The rule.** Only paid bookings count. Add rows that must not count.
- **The edges.** The first and the last day of a period. Add rows on those days, and rows just outside.
- **The empty case.** A period with no bookings. Decide what the answer is, then test for it. `sum` of no rows is `NULL`, which Python shows as `None`.

## Reconcile with the source

A tiny table tests your logic. It cannot find a load that never ran. For that, **reconcile**: compare the numbers the dashboard saved with the numbers from the source table, day by day, and list the days that differ.

There is one trap. A day that is missing on one side becomes `NULL` after a `LEFT JOIN`, and `<>` never matches `NULL`. Save this as `scratch.sql`:

```sql
WITH source(day, revenue) AS (VALUES (1, 50), (2, 70), (3, 90)),
     saved(day, revenue) AS (VALUES (1, 50), (2, 75))
SELECT s.day, s.revenue AS source_revenue, d.revenue AS saved_revenue,
       s.revenue <> d.revenue AS not_equal,
       s.revenue IS DISTINCT FROM d.revenue AS is_distinct
FROM source AS s
LEFT JOIN saved AS d ON d.day = s.day
ORDER BY s.day;
```

```bash
python run_sql.py scratch.sql
```

```
┌───────┬────────────────┬───────────────┬───────────┬─────────────┐
│  day  │ source_revenue │ saved_revenue │ not_equal │ is_distinct │
│ int32 │     int32      │     int32     │  boolean  │   boolean   │
├───────┼────────────────┼───────────────┼───────────┼─────────────┤
│     1 │             50 │            50 │ false     │ false       │
│     2 │             70 │            75 │ true      │ true        │
│     3 │             90 │          NULL │ NULL      │ true        │
└───────┴────────────────┴───────────────┴───────────┴─────────────┘
```

- Day 2 differs, and both operators say so.
- Day 3 was never saved. `<>` answers `NULL`, so a `WHERE` clause drops the row.
- `IS DISTINCT FROM` means "is different, and `NULL` counts as a value". It answers `true` for day 3.

You can run a reconciliation exercise the same way: `python run_sql.py exercises/stage7/reconcile_to_source.sql`.

## Check your own test exercises

In the first exercise, each test receives the function to test as an argument. The course passes it in. Plain `pytest` cannot, and stops with `fixture 'paid_revenue' not found`. Check that file through the course.

## Common mistakes

- Testing on the full table and copying whatever it returns as the expected answer.
- Writing a test and never seeing it fail.
- Using the same amount in every row, so a wrong total can look right.
- Testing only the middle of a period, never the first or last day.
- Comparing with `<>` when one side can be `NULL`.

Press `n` to move on.
