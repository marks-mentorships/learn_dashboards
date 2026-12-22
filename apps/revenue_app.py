"""The app under test in Stage 7. It is correct: do not change it."""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid revenue, March 2026")
cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
row = query(
    """
    SELECT count(*) AS bookings, coalesce(sum(amount), 0) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
    """,
    [city, city],
).iloc[0]
st.metric("Paid revenue", f"${row['revenue']:,.0f}")
st.metric("Paid bookings", f"{row['bookings']:,.0f}")
