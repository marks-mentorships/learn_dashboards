import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    listings = con.execute("SELECT count(*) FROM dim_listings").fetchone()[0]

st.title("Homestay")
st.metric("Listings", listings)
