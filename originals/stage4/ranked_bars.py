"""Fix a bar chart that misleads.

Run it: streamlit run exercises/stage4/ranked_bars.py
Bao says: "Hanoi earns 60 times what Hue earns!" It earns about 19 times that. The chart is wrong in three ways:
1. The revenue axis does not start at zero.
2. The cities are in alphabetical order. Sort them by revenue, largest first.
3. The bars are vertical. Put city on y and revenue on x, so the names are easy to read.
The query is correct. Do not change it.
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    by_city = con.execute("""
        SELECT city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY city
    """).df()

chart = (
    alt.Chart(by_city, title="Paid revenue by city, March 2026")
    .mark_bar(clip=True)
    .encode(
        x=alt.X("city:N", title=None),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)", scale=alt.Scale(domain=[15_000, 400_000])),
    )
)
st.altair_chart(chart)
