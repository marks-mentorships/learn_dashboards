# How Streamlit runs your script

Linh wants a page she can open, not a query result in your terminal. **Streamlit** is a Python library that turns a script into a web page. This stage builds such pages on the practice database.

## A script, not a server program

You write no routes, no HTML and no callbacks. You write a script. Streamlit runs it from top to bottom, and each `st.` call draws one thing on the page, in the order of the calls.

Start an app from the repo root, with the virtual environment active:

```bash
streamlit run scratch_app.py
```

The page opens in your browser. If it does not, go to `http://localhost:8501`. Press **Ctrl + C** in the terminal to stop the app.

## Reruns

A **widget** is a control on the page, such as a list of choices or a date picker. When the reader changes a widget, Streamlit runs the **whole script again** from the first line. That is called a **rerun**. This time the widget call returns the new value.

![A loop in four steps: the script runs from top to bottom, the page appears, the reader picks Hanoi in the City list, and the script runs again from the top. The changed value, Hanoi, is highlighted.](../../images/stage5/how_streamlit_runs/01_rerun_loop.png)

So a variable in your script does not live on from one run to the next. Every run computes it again.

## The pieces

| Call | Draws |
|---|---|
| `st.title("All time")` | a large heading |
| `st.metric("Paid bookings", "34,118")` | a label with one big value |
| `st.dataframe(table)` | a table from a pandas DataFrame |
| `st.altair_chart(chart)` | a chart made with Altair |

## Opening DuckDB

The app reads the database like this:

```python
with duckdb.connect(DB, read_only=True) as con:
    ...
```

- `read_only=True`: the app can read but cannot change the data.
- `with`: the connection closes at the end of the block, so the app does not hold the file between queries.

A DuckDB file accepts **one writing process, or several reading ones**. While another program has the file open for writing, the app fails:

```
IOException: IO Error: Could not set lock on file ".../data/homestay.duckdb": Conflicting lock is held in ...
```

Close the other program, or wait for it to finish. Then reload the page.

## The query() helper

Most later apps start with these lines.

```python
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()
```

- `os.environ.get(...)`: use the path in the environment variable `HOMESTAY_DB` if it is set, else the course database. The checker uses this to point your app at another copy of the data.
- `sql`: the query text.
- `params`: values for the `?` marks in the query. The next lesson uses them. `None` means no values.
- `.df()`: return the result as a pandas DataFrame.

`data/homestay.duckdb` is a path from the folder you are in. That is why you run apps from the repo root.

## Worked example

Save the helper above in a new file, `scratch_app.py`, in the repo root. Add these lines below it:

```python
st.title("All time")
paid = query("SELECT count(*) AS bookings FROM fct_bookings WHERE status = 'paid'")
st.metric("Paid bookings", f"{paid['bookings'][0]:,.0f}")
```

- `paid['bookings'][0]`: the column `bookings`, first row.
- `:,.0f`: add thousands separators and show no decimals.

Run `streamlit run scratch_app.py`. The page shows:

```
All time
Paid bookings
34,118
```

A table works the same way. Add:

```python
march = query("""
    SELECT channel, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    GROUP BY channel
    ORDER BY channel
""")
st.dataframe(march, hide_index=True)
```

Save and reload the page. Under the metric you now see:

| channel | bookings |
|---|---|
| direct | 660 |
| partner | 257 |
| search | 1143 |
| social | 719 |

`hide_index=True` hides the row numbers that pandas adds.

## Common mistakes

- **Running the app with `python`.** `python scratch_app.py` draws no page. Use `streamlit run`.
- **Running from another folder.** The app then cannot find `data/homestay.duckdb`. `cd` to the repo root first.
- **Keeping one connection open for the whole app.** While it is open, no other program can open the file for writing. Use `with` inside `query()`.
- **Expecting a variable to survive a click.** Each rerun starts from the first line.

Press `n` to move on.
