# Meet the tables

## Grain

The **grain** of a table is what one row stands for. Ask "one row is one what?" before you count or add anything. If you get the grain wrong, the metric is wrong.

## The three main tables

![Three tables. In dim_listings one row is one homestay. In fct_bookings one row is one booking. In fct_visits one row is one channel on one day. listing_id joins bookings to listings. Channel and day join many bookings to one visits row: direct on 2025-01-01 has 141 visits and 12 bookings.](../../images/stage0/meet_the_tables/01_three_tables.png)

| Table | One row is | Columns |
|---|---|---|
| `fct_bookings` | a booking | `booking_id`, `user_id`, `listing_id`, `created_at`, `channel`, `status`, `nights`, `amount` |
| `fct_visits` | a channel on a day | `visit_date`, `channel`, `visits` |
| `dim_listings` | a homestay | `listing_id`, `listing_name`, `city`, `price_per_night` |

- `created_at` is the date of the booking. The data runs from 2025-01-01 to 2026-03-31.
- `amount` is in whole US dollars.
- A **channel** is where the visitor came from: `direct`, `search`, `social` or `partner`.
- `listing_id` joins a booking to its homestay.
- `channel` and the day (`created_at` = `visit_date`) link bookings to visits. Many bookings match one visits row.

## Facts and dimensions

A **fact table** holds events or measurements that you count and add up, such as bookings and visits. Its name starts with `fct_` here. A **dimension table** describes the things that facts point to, such as homestays. Its name starts with `dim_`. You use dimensions to filter and group, for example revenue by `city`.

## Three statuses

Every booking has one `status`:

- `paid`: the money arrived.
- `pending`: booked, not paid yet.
- `cancelled`: the booking was called off.

Should pending bookings count as revenue? Two teams answer differently, and Stage 1 starts there.

## The other tables

You meet these later: `dash_daily_revenue` (Stage 7), `dashboard_catalog` (Stage 8), `tool_scores` and `tool_weights` (Stage 9).

## Worked example: look at the rows

Make a file named `scratch.sql` in the course folder. Git ignores it, so use it for any query you want to try.

```sql
SELECT *
FROM fct_bookings
ORDER BY booking_id
LIMIT 3;
```

```bash
python run_sql.py scratch.sql
```

```text
┌────────────┬─────────┬────────────┬────────────┬─────────┬─────────┬────────┬────────┐
│ booking_id │ user_id │ listing_id │ created_at │ channel │ status  │ nights │ amount │
│   int64    │  int64  │   int64    │    date    │ varchar │ varchar │ int64  │ int64  │
├────────────┼─────────┼────────────┼────────────┼─────────┼─────────┼────────┼────────┤
│          1 │    1509 │         48 │ 2025-01-01 │ direct  │ paid    │      4 │    600 │
│          2 │    2587 │         78 │ 2025-01-01 │ direct  │ paid    │      1 │    180 │
│          3 │     349 │         81 │ 2025-01-01 │ direct  │ paid    │      5 │   1150 │
└────────────┴─────────┴────────────┴────────────┴─────────┴─────────┴────────┴────────┘
```

Now replace the query with this one:

```sql
SELECT *
FROM fct_visits
ORDER BY visit_date, channel
LIMIT 4;
```

```text
┌────────────┬─────────┬────────┐
│ visit_date │ channel │ visits │
│    date    │ varchar │ int64  │
├────────────┼─────────┼────────┤
│ 2025-01-01 │ direct  │    141 │
│ 2025-01-01 │ partner │     59 │
│ 2025-01-01 │ search  │    401 │
│ 2025-01-01 │ social  │    366 │
└────────────┴─────────┴────────┘
```

One day has four rows, one for each channel. A row does not stand for one visit. It holds a count of visits.

## A small Streamlit app

This script is a whole web page:

```python
import duckdb
import streamlit as st

with duckdb.connect("data/homestay.duckdb", read_only=True) as con:
    st.title("Bookings")
    st.metric("All bookings", con.execute("SELECT count(*) FROM fct_bookings").fetchone()[0])
```

- `duckdb.connect(..., read_only=True)` opens the database for reading only. `with` closes it again.
- `st.title` draws a heading.
- `st.metric` draws a number with a label above it. The label comes first, the value second.
- `fetchone()[0]` takes the first value of the first row.

You start an app with `streamlit run`, not with `python`:

```bash
streamlit run my_app.py
```

The terminal prints a few lines. This is the one you need:

```text
  Local URL: http://localhost:8501
```

A browser tab usually opens by itself. If it does not, open that address yourself. The terminal stays busy while the app runs. Press **Ctrl + C** there to stop it.

When you save a change to the file, the page shows **File change** at the top right. Click **Rerun**, and Streamlit runs the script again.

The next exercise gives you a file with two gaps. Its page is empty until you fill them.

## Common mistakes

- **Running `python my_app.py`.** No page appears. Use `streamlit run my_app.py`.
- **Counting `fct_visits` rows to get visits.** `count(*)` counts channel days. Use `sum(visits)`.
- **Forgetting to save.** The app and the checker read the file on disk.
- **Typing the address of an old run.** If port 8501 is busy, use the address that the terminal prints.

Press `n` to move on.
