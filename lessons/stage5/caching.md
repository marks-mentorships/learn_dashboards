# Cache the queries

## The cost of reruns

Every click reruns the whole script, so every query runs again. This practice database answers fast. On a cloud warehouse, each query usually costs money and time, even when the answer has not changed.

## st.cache_data

A **cache** keeps a result so it can be used again. Put the decorator `@st.cache_data` on the line above a function:

```python
@st.cache_data
def load_revenue(city):
    ...
```

Streamlit stores the result under the function's arguments (and the function's code). Call it again with the same arguments and you get the stored result. The function body does not run.

![Two reruns. In the first, the call load_revenue Hanoi passes through the cache to DuckDB. In the second, the same call stops at the cache, which has a clock that says ttl 600.](../../images/stage5/caching/01_two_reruns.png)

## ttl: how long a result stays valid

**ttl** means "time to live". It is the number of seconds a stored result stays valid. After that, the next call runs the query again.

```python
@st.cache_data(ttl=3600)   # one hour
```

Without `ttl`, a result never expires. Yesterday's numbers can stay on screen until the app restarts. Choose the value from how often the data loads. Data that loads once a night does not need a limit of a few seconds.

## All users share the cache

The cache belongs to the app, not to one browser tab. A result that Linh's click stored is also served to Hoa. Never cache a result that only one user may see, unless the user is one of the function's arguments.

## st.cache_resource

`@st.cache_resource` is for one shared object, such as a connection to a database server. It hands back the object itself, not a copy. This course opens DuckDB for each query, so it does not need it.

## Clear the cache

- In the browser, press `C`, then click **Clear caches** in the box that opens.
- In code, call `st.cache_data.clear()`.

The next call of the function runs the query again.

## Worked example

Replace everything in `scratch_app.py` with this:

```python
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=3600)
def load_revenue(city):
    print(f"asking DuckDB for {city}")
    with duckdb.connect(DB, read_only=True) as con:
        sql = """
            SELECT sum(amount)
            FROM fct_bookings
            JOIN dim_listings USING (listing_id)
            WHERE status = 'paid' AND city = ?
              AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
        """
        return con.execute(sql, [city]).fetchone()[0]


city = st.selectbox("City", ["Hanoi", "Da Nang"])
st.metric("Paid revenue, January 2026", f"${load_revenue(city):,.0f}")
```

- `print(...)`: writes to the terminal, so you can see when the function body runs.
- `fetchone()[0]`: the first value of the first row, without a DataFrame.

Run it. Pick Da Nang, then Hanoi, then Da Nang again. The page shows `$445,970` for Hanoi and `$349,410` for Da Nang. The terminal shows only:

```
asking DuckDB for Hanoi
asking DuckDB for Da Nang
```

One line for each city, not one for each click.

## Common mistakes

- **No `ttl`.** New data never reaches a page that already has a stored result.
- **Reading a value the function does not take as an argument.** If the function uses a global `city`, the cache cannot tell the cities apart and can return the wrong one. Pass it in.
- **Forgetting that SQL and values are both arguments.** A cached `query(sql, params)` stores one result for each pair.
- **Expecting a print on each click.** A stored result does not run the function body.

Press `n` to move on.
