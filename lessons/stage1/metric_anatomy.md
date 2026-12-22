# The parts of a metric definition

## A name is not a definition

"Revenue" sounds clear. Hoa and Bao both used the word, and they got two numbers.

A **metric definition** is everything needed to compute a metric the same way twice.

## The parts

A definition has a name and seven parts.

| Part | The question it answers |
|---|---|
| expression | What do you calculate? |
| table | From which table? |
| filter | Which rows count? |
| time column | Which date puts a row in a month? |
| unit | What is the number measured in? |
| description | What does it mean, in one plain sentence? |
| owner | Who do you ask? |

![A definition card named paid revenue lists seven parts: add up amount, fct_bookings, paid bookings only, booking date, US dollars, pending and cancelled left out, owner An. The marketing and sales dashboards both read from it and both show 1.20M.](../../images/stage1/metric_anatomy/01_definition_card.png)

## A worked card: paid bookings

```yaml
name: paid_bookings
description: Number of bookings with status paid, by booking date. Pending and cancelled bookings are left out.
expression: count(*)
table: fct_bookings
filter: status = 'paid'
time_column: created_at
unit: bookings
owner: An
```

- `expression` counts rows.
- `filter` is a SQL condition, without the word `WHERE`.
- `time_column` is a column name from the table.

## The time column matters

Take one made-up booking. A guest books on 30 March, pays on 2 April and stays on 10 May.

| Time column | Month that gets the money |
|---|---|
| booking date | March |
| payment date | April |
| stay date | May |

The same booking lands in a different month for each choice. This course uses the booking date, `created_at`. It is the only one of the three dates in `fct_bookings`.

## Where the definition lives

Common places:

- a **view** in the database
- a **semantic layer**, a tool that stores metric definitions and writes the SQL for them
- a YAML file

The place matters less than there being only one.

## A view as the shared definition

A **view** is a saved query with a name. It stores the SQL, not the rows, so it always reads the current data.

This view defines paid bookings for each day:

```sql
CREATE OR REPLACE VIEW metric_daily_bookings AS
SELECT created_at AS day, count(*) AS bookings
FROM fct_bookings
WHERE status = 'paid'
GROUP BY day;
```

- `CREATE OR REPLACE VIEW` makes the view, or replaces it if it exists.
- The status rule is inside the view. Nobody who reads it has to remember the rule.

Put that SQL in `scratch.sql` and run `python run_sql.py scratch.sql`. It prints:

```
Done. The last statement was not a SELECT.
```

Now replace the text in `scratch.sql` with a `SELECT` from the view, and run it again:

```sql
SELECT * FROM metric_daily_bookings
ORDER BY day DESC
LIMIT 3;
```

```
┌────────────┬──────────┐
│    day     │ bookings │
│    date    │  int64   │
├────────────┼──────────┤
│ 2026-03-31 │       79 │
│ 2026-03-30 │       77 │
│ 2026-03-29 │      102 │
└────────────┴──────────┘
```

You use the same two steps in this stage to run your own view and look at it.

Write `AS` before an alias. This query leaves it out:

```sql
SELECT created_at day FROM fct_bookings;
```

```
Parser Error: syntax error at or near "day"

LINE 1: SELECT created_at day FROM fct_bookings;
                          ^^^
```

`day` is a keyword in DuckDB, so `created_at AS day` works and `created_at day` does not.

## Changing a definition

A definition can change. When it does:

1. **Announce it.** Tell the people who read the number.
2. **Date it.** Write down when the new rule started.
3. **Say what past numbers do.** Either they are recalculated, or they keep the old rule.

## Common mistakes

- **Giving only a name and a formula.** Without a filter, two people count different rows.
- **Leaving out the time column.** Monthly totals then differ between reports.
- **Copying the rule into every dashboard.** One copy changes and the others do not.
- **Naming a team as owner.** Name one person.

## Run your work

For the exercises next, run a `.sql` file with `python run_sql.py <file>`, then check it from the course menu. The `.yml` card is not run with `run_sql.py`. Fill it in and check it.

Press `n` to move on.
