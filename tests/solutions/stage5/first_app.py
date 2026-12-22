import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    GROUP BY city
    ORDER BY revenue DESC
""")

st.title("Homestay revenue")
st.metric("Paid revenue", f"${by_city['revenue'].sum():,.0f}")
st.dataframe(by_city, hide_index=True)
