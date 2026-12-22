import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    by_city = con.execute("""
        SELECT city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY city ORDER BY revenue DESC
    """).df()
st.altair_chart(alt.Chart(by_city).mark_bar().encode(x="revenue:Q", y="city:N"))
