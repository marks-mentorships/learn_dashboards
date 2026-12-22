"""A page whose parts disagree.

Run it: streamlit run exercises/stage6/one_page.py
Choose a month and add up the city bars. The total is not the same as the KPI.
1. Fix the city query: it must use the same definition and the same month as the KPI.
2. Put the parts in reading order: month filter, KPI, trend chart, city chart.
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


trend = query("""
    SELECT strftime(created_at, '%Y-%m') AS month, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY month
    ORDER BY month DESC
""")
month = st.selectbox("Month", trend["month"], key="month")

# TODO: this query ignores the chosen month and does not use the paid rule
by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status <> 'cancelled' AND created_at >= DATE '2026-03-01'
    GROUP BY city
""")

# TODO: the charts and the metric below are not in reading order
st.altair_chart(
    alt.Chart(by_city, title="Paid revenue by city")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="USD"), y=alt.Y("city:N", sort="-x", title=None))
)
# `month` is text here, such as 2026-03. The type O (ordinal) keeps such names in order.
st.altair_chart(
    alt.Chart(trend, title="Paid revenue by month")
    .mark_line(point=True)
    .encode(x=alt.X("month:O", title=None), y=alt.Y("revenue:Q", title="USD"))
)
revenue = trend.loc[trend["month"] == month, "revenue"].iloc[0]
st.metric("Paid revenue", f"${revenue:,.0f}")
