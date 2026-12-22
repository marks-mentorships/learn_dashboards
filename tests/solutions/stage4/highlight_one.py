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
        detail="city:N",
        color=alt.when(alt.datum.city == "Da Nang").then(alt.value("#6d28d9")).otherwise(alt.value("lightgray")),
    )
)
st.altair_chart(chart)
