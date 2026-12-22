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
    .mark_bar()
    .encode(
        x=alt.X("revenue:Q", title="Paid revenue (USD)"),
        y=alt.Y("city:N", title=None, sort="-x"),
    )
)
st.altair_chart(chart)
