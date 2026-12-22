import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid' GROUP BY month, city
    """).df()
st.altair_chart(alt.Chart(monthly).mark_line().encode(
    x="month:T", y="revenue:Q",
    color=alt.condition(alt.datum.city == "Da Nang", alt.value("#6d28d9"), alt.value("lightgray")),
))
