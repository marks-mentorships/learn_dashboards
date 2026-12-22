"""Let the reader choose a city.

Run it: streamlit run exercises/stage5/city_filter.py
1. Add a selectbox with the label City and key="city".
   Options: "All cities" first, then every city from the database in alphabetical order.
2. Make the metric follow the choice. Pass the city as a query parameter (?), not with an f-string.
The metric shows paid revenue for March 2026.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid revenue, March 2026")

cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
# TODO: city = st.selectbox(...)

result = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      -- TODO: the city rule
""")
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
