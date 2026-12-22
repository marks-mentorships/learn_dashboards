import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
        FROM fct_bookings
        WHERE status = 'paid'
        GROUP BY month
        ORDER BY month
    """).df()

chart = (
    alt.Chart(monthly, title="Paid revenue grew through 2025 and dipped in February 2026")
    .mark_line(point=True)
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
    )
)
st.altair_chart(chart)
