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
growth = march["revenue"] / february["revenue"] - 1
left.metric("Paid revenue", f"${march['revenue']:,.0f}", f"{growth:+.1%}")
points = 100 * (march["cancellation_rate"] - february["cancellation_rate"])
right.metric("Cancellation rate", f"{march['cancellation_rate']:.1%}", f"{points:+.1f} pp", delta_color="inverse")
