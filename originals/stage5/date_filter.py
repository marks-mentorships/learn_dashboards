"""Paid revenue in Hue for any date range.

Run it: streamlit run exercises/stage5/date_filter.py
It works until you click. Try it: pick only a start date. Then pick 2026-03-05 as both the start and
the end: nobody booked in Hue that day. Fix both cases:
1. While only one date is chosen, show st.info("Choose a start and an end date.") and stop.
2. When there are no paid bookings, show st.info("No paid bookings in this period.") and no metric.
Both the start and the end date are included in the total.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Hue")

limits = query("SELECT min(created_at) AS first, max(created_at) AS last FROM fct_bookings")
first, last = limits["first"][0].date(), limits["last"][0].date()
dates = st.date_input("Booked between", (first, last), min_value=first, max_value=last, key="dates")

start, end = dates  # TODO: this fails when `dates` holds one date

revenue = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue' AND created_at BETWEEN ? AND ?
""", [start, end])["revenue"][0]

st.metric("Paid revenue", f"${revenue:,.0f}")  # TODO: no metric when there is nothing to show
