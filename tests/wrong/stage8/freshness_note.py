import os
from datetime import date

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
TODAY = date.fromisoformat(os.environ.get("HOMESTAY_TODAY", "2026-04-01"))

st.title("Homestay revenue")

with duckdb.connect(DB, read_only=True) as con:
    data_through = con.execute("SELECT max(created_at) FROM fct_bookings").fetchone()[0]

st.caption(f"Data through {data_through}")
age = (TODAY - data_through).days
if age >= 7:
    st.warning(f"The data is {age} days old.")
