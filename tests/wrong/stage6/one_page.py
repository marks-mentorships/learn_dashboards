import os

import altair as alt
import duckdb
import streamlit as st


def query(sql, params=None):
    with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
        return con.execute(sql, params).df()


trend = query("""SELECT strftime(created_at, '%Y-%m') AS month, sum(amount) AS revenue
                 FROM fct_bookings WHERE status = 'paid' GROUP BY month ORDER BY month DESC""")
month = st.selectbox("Month", trend["month"], key="month")
by_city = query("""SELECT city, sum(amount) AS revenue FROM fct_bookings JOIN dim_listings USING (listing_id)
                   WHERE status = 'paid' AND created_at >= DATE '2026-03-01' GROUP BY city""")
st.metric("Paid revenue", f"${trend.loc[trend['month'] == month, 'revenue'].iloc[0]:,.0f}")
st.altair_chart(alt.Chart(trend).mark_line().encode(x="month:O", y="revenue:Q"))
st.altair_chart(alt.Chart(by_city).mark_bar().encode(x="revenue:Q", y="city:N"))
