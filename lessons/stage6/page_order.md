# Lay out the page

Hoa opens the dashboard between two meetings. She has ten seconds. She needs the main numbers first, and each number needs something to compare it with.

## Top to bottom

People read a page from the top. Put the most important thing there.

1. **KPI row**: the three to five numbers the team watches most, side by side. A **KPI** is a key performance indicator. With more than five, nothing stands out.
2. **Trend**: how the main number moved over time.
3. **Breakdown**: which city or channel makes up the number.
4. **Detail**: the rows behind it, for the reader who wants to check.

![A page in four bands, read from top to bottom. A KPI row for January 2026 shows paid revenue of 1,333,160 dollars, 2,947 paid bookings and an average booking value of 452 dollars. Below it are a monthly revenue trend, revenue bars by city, and a table of booking rows.](../../images/stage6/page_order/01_four_bands.png)

## A KPI row in Streamlit

Here are two numbers for January 2026, side by side. Save this as `kpi_example.py` in the course folder:

```python
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def month_totals(first_day):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute("""
            SELECT
                sum(amount) FILTER (WHERE status = 'paid') AS revenue,
                count(*) FILTER (WHERE status = 'paid') AS bookings,
                count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate
            FROM fct_bookings
            WHERE date_trunc('month', created_at) = ?
        """, [first_day]).df().iloc[0]


december = month_totals("2025-12-01")
january = month_totals("2026-01-01")

st.title("January 2026")
left, right = st.columns(2)
left.metric("Paid revenue", f"${january['revenue']:,.0f}")
right.metric("Paid bookings", f"{january['bookings']:,.0f}")
```

Run it:

```bash
streamlit run kpi_example.py
```

Under the title you see:

```
Paid revenue          Paid bookings
$1,333,160            2,947
```

- `st.columns(2)` makes two columns of equal width and returns both.
- `left.metric(label, value)` puts one number in the left column. `st.metric` would put it on the page itself.
- `.iloc[0]` takes the first row of the result, so `january['revenue']` is one number.

## Format the numbers

A raw `1333160.0` is hard to read. Format it in an f-string:

| Code | Shows | Use it for |
|---|---|---|
| `f"${x:,.0f}"` | `$1,333,160` | money |
| `f"{x:,.0f}"` | `2,947` | counts |
| `f"${x:,.0f}"` | `$452` | an average such as 452.38 |
| `f"{x:.1%}"` | `7.8%` | a rate such as 0.0776 |

- `,` adds the thousands separators.
- `.0f` keeps no decimals.
- `.1%` multiplies by 100, keeps one decimal and adds `%`.

Round to what the reader can use. Nobody decides anything because of 38 cents. A headline may even say `$1.33M`.

## Add a delta

A number alone does not say if things are good. A **delta** is the change from an earlier period. It is the third argument of `st.metric`.

Add this to the end of `kpi_example.py`, then reload the page in your browser:

```python
growth = january["bookings"] / december["bookings"] - 1
st.metric("Paid bookings", f"{january['bookings']:,.0f}", f"{growth:+.1%}")

points = 100 * (january["cancellation_rate"] - december["cancellation_rate"])
st.metric("Cancellation rate", f"{january['cancellation_rate']:.1%}", f"{points:+.1f} pp",
          delta_color="inverse")
```

The two new metrics show:

```
Paid bookings
2,947
↑ +6.7%      (green)

Cancellation rate
7.8%
↓ -0.2 pp    (green)
```

- `+` in the format always writes the sign: `+6.7%`, `-0.2`.
- Streamlit reads the sign. A delta that starts with `-` gets a down arrow and red. A positive delta gets an up arrow and green.
- A delta of zero, such as `0.0%`, is gray with no arrow.
- `delta_color="inverse"` swaps red and green. Use it when up is bad. Fewer cancellations are good, so this fall is green. The arrow still points down.

## Percent or percentage points

A rate is already a percentage, so "it went up 10%" can mean two things.

The cancellation rate was 7.76% in January 2026 and 8.75% in February.

- The **percentage point** change is the difference of the two rates: 8.75 - 7.76 = about **1.0 pp**.
- The **percent** change compares that difference with the old rate: 0.99 / 7.76 = about **13%**.

Both are correct. For a rate, show points and write `pp`, so the reader knows which one you mean.

## One page, one filter set

Every part of the page must answer to the same filter and the same definition. If the KPI counts paid bookings in Hue and the chart under it counts all cities, the reader stops trusting both.

Write the shared rule once and pass the same value to every query. Save this as a new file, `city_example.py`:

```python
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

city = st.selectbox("City", ["Hanoi", "Hue"], key="city")

PAID_JANUARY = """
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND date_trunc('month', created_at) = DATE '2026-01-01'
      AND city = ?
"""

with duckdb.connect(DB, read_only=True) as con:
    total = con.execute("SELECT sum(amount) " + PAID_JANUARY, [city]).fetchone()[0]
    by_channel = con.execute(
        "SELECT channel, sum(amount) AS revenue " + PAID_JANUARY + " GROUP BY channel", [city]
    ).df()

st.metric("Paid revenue", f"${total:,.0f}")
st.dataframe(by_channel)
```

Run it:

```bash
streamlit run city_example.py
```

With `Hue` selected, you see (the rows may come in another order):

```
Paid revenue
$22,970

    channel   revenue
0   partner      1470
1   social       7460
2   direct       5820
3   search       8220
```

The rows of the table add up to the KPI, for either city. Check that on your own pages: add up the parts and compare.

The page shows elements in the order your script calls them. So to move something up, move its code up. One exception: what you put in a column appears where you called `st.columns`, even if you fill the column later.

## Common mistakes

- **Too many KPIs.** Ten numbers at the top are a table, not a summary.
- **No comparison.** `$1,333,160` alone does not say if January was good.
- **Green for bad news.** Cancellations, costs and errors need `delta_color="inverse"`.
- **Writing `%` for a difference of two rates.** Write `pp`.
- **Parts that do not add up.** One query has a different status rule or period from the others.

Press `n` to move on.
