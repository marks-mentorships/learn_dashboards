# Honest axes and quiet colors

Every number on a chart can be correct while the chart still misleads. These are the choices that do it.

## Bars start at zero

The **length** of a bar is its value. Cut the axis and the lengths stop meaning anything.

In March 2026, Hanoi earned 394,020 USD and Da Nang 316,520 USD. Hanoi is 1.24 times Da Nang. Now start the axis at 300,000. Only the part above 300,000 is drawn: 94,020 for Hanoi and 16,520 for Da Nang. The Hanoi bar looks **5.7 times** as long.

![The six cities of March 2026 twice. Left: the axis starts at 15,000 and the cities are in alphabetical order, so Hue has almost no bar. Right: the axis starts at zero and the bars are sorted from Hanoi down to Hue.](../../images/stage4/honest_axes/01_cut_and_zero.png)

In Altair a bar starts at zero unless you change the scale. This line cuts the axis:

```python
y=alt.Y("revenue:Q", scale=alt.Scale(domain=[300_000, 400_000]))
```

A cut bar chart also needs `mark_bar(clip=True)`, or the bars run out below the chart. If you see that setting, check the axis.

A **line** may start somewhere else, because the reader looks at the slope, not at a length. Altair includes zero on a line chart too. Add `scale=alt.Scale(zero=False)` to let the axis start near the data, and keep the numbers on the axis visible.

## Sort by value, and lay bars flat

Alphabetical order rarely means anything to the reader. Sort bars by value. Keep another order only when it has a meaning, such as months or age groups.

**Horizontal bars** leave room for long names. Put the names on `y` and the numbers on `x`. Save this as `channels_sorted.py` in the course folder:

```python
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    by_channel = con.execute("""
        SELECT channel, sum(amount) AS revenue
        FROM fct_bookings
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY channel
    """).df()

st.altair_chart(
    alt.Chart(by_channel, title="Paid revenue by channel, March 2026")
    .mark_bar()
    .encode(
        x=alt.X("revenue:Q", title="Paid revenue (USD)"),
        y=alt.Y("channel:N", title=None, sort="-x"),
    )
)
```

Run it with `streamlit run channels_sorted.py`. From top to bottom you see search, social, direct and partner.

- `sort="-x"` orders the names by the `x` value, largest first.
- By default Altair ignores the order of your rows and sorts names by the alphabet. So `ORDER BY` in the query does not sort the bars.
- `title=None` removes the axis title. The channel names need no label.

## One color for one message

Four or six colors make the reader search a legend. Decide what you want to say. Draw that in one strong color and everything else in light gray.

Here is paid revenue by month for each channel, with social as the message. Add this to the end of `channels_sorted.py` and reload the page:

```python
with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, channel, sum(amount) AS revenue
        FROM fct_bookings
        WHERE status = 'paid'
        GROUP BY month, channel
        ORDER BY month, channel
    """).df()

st.altair_chart(
    alt.Chart(monthly, title="Paid revenue: social and the other channels")
    .mark_line()
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
        detail="channel:N",
        color=alt.when(alt.datum.channel == "social")
        .then(alt.value("#6d28d9"))
        .otherwise(alt.value("lightgray")),
    )
)
```

You see three gray lines and one violet line. The violet one drops sharply in February 2026.

- `alt.datum.channel` means "the `channel` value of this row".
- `alt.when(...).then(...).otherwise(...)` picks one of two values.
- `alt.value(...)` is a fixed value, here a color, not a column.
- `detail="channel:N"` draws one line for each channel. Without it, Altair no longer knows where one line ends and the next begins.

The gray lines have no names now, so the title says what they are.

## Color blindness

Some readers cannot tell red from green. Do not use those two colors alone to separate good from bad. A strong color against light gray differs in lightness too, so it still works.

## Two y axes

A chart with a left axis and a right axis lets you choose both scales. By moving them you can make any two lines cross, or seem to move together. Draw two charts, one under the other.

## Common mistakes

- Starting a bar chart above zero to "show the difference better".
- Expecting `ORDER BY` to sort the bars.
- Giving every category its own color when only one matters.
- Fixing the color and forgetting `detail`, which joins all the rows into one zigzag.

Press `n` to move on.
