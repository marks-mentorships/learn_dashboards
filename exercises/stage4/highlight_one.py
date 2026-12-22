"""Six lines in six colors: nobody can find Da Nang.

Run it: streamlit run exercises/stage4/highlight_one.py
Linh wants to see how Da Nang does against the other cities.
1. Keep one line for each city, but draw the other five in lightgray.
2. Give Da Nang one strong color.
With a fixed color, Altair no longer knows where one city ends and the next begins,
so tell it with detail="city:N".
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid'
        GROUP BY month, city
        ORDER BY month, city
    """).df()

chart = (
    alt.Chart(monthly, title="Paid revenue: Da Nang and the other cities")
    .mark_line()
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
        color=alt.Color("city:N"),  # TODO: a condition instead of six colors
    )
)
st.altair_chart(chart)
