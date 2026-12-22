import os

import duckdb
import pandas as pd
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Hue")

limits = query("SELECT min(created_at) AS first, max(created_at) AS last FROM fct_bookings")
first, last = limits["first"][0].date(), limits["last"][0].date()
dates = st.date_input("Booked between", (first, last), min_value=first, max_value=last, key="dates")

if len(dates) != 2:
    st.info("Choose a start and an end date.")
    st.stop()
start, end = dates

revenue = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue' AND created_at BETWEEN ? AND ?
""", [start, end])["revenue"][0]

if pd.isna(revenue):
    st.info("No paid bookings in this period.")
else:
    st.metric("Paid revenue", f"${revenue:,.0f}")
