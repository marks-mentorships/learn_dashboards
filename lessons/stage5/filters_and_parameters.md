# Filters that reach the query

Hoa asks for March bookings from social. Bao asks for the same number for another channel. A widget lets each of them choose, and the query must follow the choice.

## A widget returns a value

```python
channel = st.selectbox("Channel", ["direct", "partner", "search", "social"], key="channel")
```

- `"Channel"`: the label on the page.
- The list: the choices. The first one is selected when the page opens.
- `key="channel"`: a stable name for the widget. The checker finds the widget by it.
- `channel`: the chosen text. After the reader picks another one, the script reruns and this holds the new text.

## Options come from the data

Do not type the list by hand. A new value in the data would be missing from it. Ask the database:

```python
channels = query("SELECT DISTINCT channel FROM fct_bookings ORDER BY channel")["channel"].tolist()
channel = st.selectbox("Channel", channels, key="channel")
```

`.tolist()` turns the column into a plain Python list.

## Parameters

Put a `?` in the SQL where a value goes. Pass the values as a list, in the same order as the marks.

```python
query("SELECT count(*) AS bookings FROM fct_bookings WHERE channel = ?", [channel])
```

![The value social moves from the Channel list into the question mark of a query, and the result 719 travels back to the metric Paid bookings.](../../images/stage5/filters_and_parameters/01_value_into_query.png)

Never build SQL from widget text with an f-string:

```python
f"... WHERE city = '{city}'"   # do not do this
```

- A quote in a name breaks it. For a city named `Vung Tau's Coast`, the quote after `Tau` ends the text early, and DuckDB stops with a `Parser Error`.
- An attacker who can send their own text can change what the query reads.

With `?`, the value is always data. It is never read as SQL.

## An "All" choice

Add one extra option in front of the list:

```python
channel = st.selectbox("Channel", ["All channels", *channels], key="channel")
```

`*channels` puts every item of the list here. The filter then needs one rule:

```sql
AND (? = 'All channels' OR channel = ?)
```

The rule has two marks, so pass the value twice: `[channel, channel]`. With `All channels`, the first part is true for every row. With `social`, only social rows pass.

## A date range

`st.date_input` with two dates as its starting value lets the reader choose a range. It returns a **tuple**:

```python
from datetime import date

picked = st.date_input("Visit dates", (date(2026, 1, 1), date(2026, 1, 31)), key="visit_dates")
```

The reader clicks the start first, then the end. Between the two clicks, the app reruns and the tuple holds **only one date**. So check its length before you use both:

```python
if len(picked) < 2:
    st.warning("Waiting for the second date.")
    st.stop()
first_day, last_day = picked
```

`st.stop()` ends the run at that line. Nothing below it is drawn.

## No rows

`count(*)` over no rows is `0`. `sum()` over no rows is `NULL`. In a DataFrame, that `NULL` becomes `nan` ("not a number"), and a formatted metric shows `$nan`.

Partner sites send no traffic on Mondays, so 2 March 2026 has no paid partner booking:

```python
total = query("""
    SELECT sum(amount) AS revenue FROM fct_bookings
    WHERE status = 'paid' AND channel = 'partner' AND created_at = DATE '2026-03-02'
""")["revenue"][0]
st.write(f"${total:,.0f}")
```

```
$nan
```

`pd.isna(total)` is true for such a value (`import pandas as pd`). Test for it, and tell the reader in words, for example with `st.info(...)`.

## Worked example

Put this below the `query()` helper in `scratch_app.py`:

```python
channels = query("SELECT DISTINCT channel FROM fct_bookings ORDER BY channel")["channel"].tolist()
channel = st.selectbox("Channel", ["All channels", *channels], key="channel")
result = query("""
    SELECT count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All channels' OR channel = ?)
""", [channel, channel])
st.metric("Paid bookings", f"{result['bookings'][0]:,.0f}")
```

The page opens on `All channels` and shows `2,779`. Pick `social` and it shows `719`.

## Common mistakes

- **One value for two marks.** DuckDB needs one value for each `?`.
- **Quotes around the mark.** `'?'` is the text "?", not a parameter. Write `?` alone.
- **Unpacking the dates at once.** `first_day, last_day = picked` raises `ValueError` while only one date is chosen.
- **Testing a sum with `== None`.** The value is `nan`, so the test is false. Use `pd.isna`.

Press `n` to move on.
