"""Every click runs every query again. Fix that.

Run it: streamlit run exercises/stage5/cache_queries.py
Watch the terminal while you change the city back and forth. Each line is one query.
1. Cache the `query` function with st.cache_data.
2. Give the cache a time limit of 10 minutes (ttl), so that new data still arrives.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


# TODO: cache this function
def query(sql, params=None):
    print("query sent to DuckDB")
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid bookings, March 2026")
cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
result = query("""
    SELECT count(*) AS bookings
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid bookings", f"{result['bookings'][0]:,.0f}")
