import os

import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    months = con.execute("""
        SELECT date_trunc('month', created_at) AS month, sum(amount) FILTER (WHERE status = 'paid') AS revenue,
               count(*) FILTER (WHERE status = 'cancelled') / count(*) AS rate
        FROM fct_bookings WHERE created_at >= DATE '2026-02-01' GROUP BY month ORDER BY month
    """).df()
a, b = months.iloc[0], months.iloc[1]
st.metric("Paid revenue", f"${b['revenue']:,.0f}", f"{b['revenue'] / a['revenue'] - 1:+.1%}")
st.metric("Cancellation rate", f"{b['rate']:.1%}", f"{100 * (b['rate'] - a['rate']):+.1f} pp")
