"""Draw paid revenue by month as a trend.

Run it: streamlit run exercises/stage4/revenue_trend.py
Change the chart, not the query:
1. Use a line (mark_line) instead of bars.
2. Put month on x as a time field (type T), not as names (type N).
3. Give the y axis a title that includes the unit: Paid revenue (USD).
4. Give the chart a title that says what the reader sees.
"""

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
    alt.Chart(monthly, title="TODO")
    .mark_bar()
    .encode(
        x=alt.X("month:N"),
        y=alt.Y("revenue:Q"),
    )
)
st.altair_chart(chart)
