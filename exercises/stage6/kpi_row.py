"""Build the KPI row for March 2026.

Run it: streamlit run exercises/stage6/kpi_row.py
Show three metrics side by side, in this order:
   Paid revenue            for example $1,200,000
   Paid bookings           for example 2,779
   Average booking value   for example $432 (paid revenue / paid bookings)
Each metric goes in its own column of st.columns(3).
"""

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
st.metric("Paid revenue", march["revenue"])  # TODO: columns, formats and the other two metrics
