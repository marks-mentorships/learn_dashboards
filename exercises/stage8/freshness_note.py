"""Tell the reader how fresh the data is.

Run it: streamlit run exercises/stage8/freshness_note.py
Try an old page too:   HOMESTAY_TODAY=2026-04-09 streamlit run exercises/stage8/freshness_note.py
1. Always show st.caption("Data through 2026-03-31"), with the last booking date from the data.
2. When that date is more than 2 days before TODAY, also show st.warning("The data is 9 days old."),
   with the real number of days.
"""

import os
from datetime import date

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
# The practice data ends in March 2026, so "today" is fixed. A real app uses date.today().
TODAY = date.fromisoformat(os.environ.get("HOMESTAY_TODAY", "2026-04-01"))

st.title("Homestay revenue")

with duckdb.connect(DB, read_only=True) as con:
    data_through = con.execute("SELECT max(created_at) FROM fct_bookings").fetchone()[0]

st.caption("Data through today")  # TODO: the real date, and the warning
