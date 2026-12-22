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

result = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
