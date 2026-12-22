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

by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = ?
    GROUP BY city
""", [month])

revenue = trend.loc[trend["month"] == month, "revenue"].iloc[0]
st.metric("Paid revenue", f"${revenue:,.0f}")
st.altair_chart(
    alt.Chart(trend, title="Paid revenue by month")
    .mark_line(point=True)
    .encode(x=alt.X("month:O", title=None), y=alt.Y("revenue:Q", title="USD"))
)
st.altair_chart(
    alt.Chart(by_city, title="Paid revenue by city")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="USD"), y=alt.Y("city:N", sort="-x", title=None))
)
