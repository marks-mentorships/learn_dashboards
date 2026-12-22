"""Compare March 2026 with February 2026.

Run it: streamlit run exercises/stage6/kpi_delta.py
1. Paid revenue: add a delta with the change in percent, one decimal and a sign, such as +17.6%.
2. Cancellation rate: add a delta in percentage points, such as -1.5 pp.
   Fewer cancellations are good, so the colors must be swapped for this metric.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


months = query("""
    SELECT
        date_trunc('month', created_at) AS month,
        sum(amount) FILTER (WHERE status = 'paid') AS revenue,
        count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate
    FROM fct_bookings
    WHERE created_at >= DATE '2026-02-01'
    GROUP BY month
    ORDER BY month
""")
february, march = months.iloc[0], months.iloc[1]

left, right = st.columns(2)
left.metric("Paid revenue", f"${march['revenue']:,.0f}")  # TODO: delta
right.metric("Cancellation rate", f"{march['cancellation_rate']:.1%}")  # TODO: delta and its color
