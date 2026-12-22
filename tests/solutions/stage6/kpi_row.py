import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


march = query("""
    SELECT sum(amount) AS revenue, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
""").iloc[0]

st.title("March 2026")
revenue, bookings, value = st.columns(3)
revenue.metric("Paid revenue", f"${march['revenue']:,.0f}")
bookings.metric("Paid bookings", f"{march['bookings']:,.0f}")
value.metric("Average booking value", f"${march['revenue'] / march['bookings']:,.0f}")
