# From question to chart

## Say the question first

An asks you for "a chart of bookings". That is not enough to choose one. Ask what she wants to know, and say it as one question. The question picks the chart.

## Six questions, six charts

| The question is about | Example | Chart |
|---|---|---|
| change over time | How did visits change each day in March? | line |
| comparing categories | Which channel brought the most bookings? | bar |
| parts of a total in a few periods | How did the cities split bookings in each quarter? | stacked bar |
| the relation between two numbers | Do days with more visits get more bookings? | scatter |
| how values are spread | How many visits does a usual day get? | histogram |
| one value now | How many guests paid this month? | single number |

![Six small charts, each with its question: a line of daily visits in March, bars of March bookings by channel, stacked bars of bookings by city for five quarters, a scatter of daily visits and bookings, a histogram of daily visits, and a single number, 1,989 guests in March 2026.](../../images/stage4/question_to_chart/01_six_questions.png)

## Altair in one paragraph

This course draws charts with **Altair**, a Python library. You give it **data** (a DataFrame), a **mark** (the shape: `mark_line`, `mark_bar`) and **encodings** that connect columns to what you see: `x`, `y` and `color`. Each column has a type, written after a colon:

- `:T` is **time**, such as `visit_date:T`. Dates sit on a time axis in order.
- `:Q` is a **number** (quantitative), such as `bookings:Q`.
- `:N` is a **name** (nominal), such as `channel:N`. Each value is a separate category.

## A chart needs words

Give every chart a **title** that says what the reader sees. Give every axis a title with its **unit**, such as USD or count. A reader should not have to ask what the numbers are.

## Worked example: bookings by channel

Which channel brought the most paid bookings in March 2026? This compares categories, so use bars. Save this as `channels.py` in the course folder:

```python
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    by_channel = con.execute("""
        SELECT channel, count(*) AS bookings
        FROM fct_bookings
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY channel
    """).df()

chart = (
    alt.Chart(by_channel, title="Search brought the most paid bookings in March 2026")
    .mark_bar()
    .encode(
        x=alt.X("channel:N", title="Channel"),
        y=alt.Y("bookings:Q", title="Paid bookings (count)"),
    )
)
st.altair_chart(chart)
```

```bash
streamlit run channels.py
```

- `duckdb.connect(..., read_only=True)` opens the database without changing it. `.df()` returns a DataFrame.
- `alt.Chart(by_channel, title=...)` takes the data and the chart title.
- `.mark_bar()` draws one bar for each row.
- `x=alt.X("channel:N", ...)` puts the channel names across the page.
- `y=alt.Y("bookings:Q", ...)` makes the height of each bar the number of bookings.
- `st.altair_chart(chart)` shows the chart on the page.

The page shows four bars: direct 660, partner 257, search 1,143 and social 719. They are in alphabetical order. The next lesson sorts them. Press `Ctrl+C` in the terminal to stop the app.

## Pies

People compare lengths better than angles. In a pie with four channels, it is hard to see whether social (719) is bigger than direct (660). With bars it is easy. Use a bar chart when there are more than two or three parts.

## Common mistakes

- Picking the chart from a menu before saying the question.
- Using bars with text labels for a long series of months. A trend needs a line on a time axis.
- Writing `:N` for a date. Altair then treats each date as a separate name.
- Leaving out the unit on an axis.

Press `n` to move on.
