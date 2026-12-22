"""A first dashboard for Linh: March 2026.

Run it: streamlit run exercises/stage5/first_app.py
1. Title: Homestay revenue
2. A metric with the label "Paid revenue" that shows March 2026 paid revenue, such as $1,200,000.
3. A table (st.dataframe) with one row for each city and the columns city and revenue,
   largest revenue first.
"""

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
    WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'  -- TODO: the paid rule
    GROUP BY city
""")

# TODO: title, metric and table. The total is by_city["revenue"].sum().
