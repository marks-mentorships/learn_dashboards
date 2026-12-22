import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    rows = con.execute("SELECT * FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid'").df()
st.title("Homestay revenue")
st.caption("Data through 2026-03-31")
city = st.selectbox("City", ["All cities", *sorted(rows["city"].unique())], key="city")
march = rows[(rows["created_at"] >= "2026-03-01") & ((rows["city"] == city) | (city == "All cities"))]
st.metric("Paid revenue", f"${march['amount'].sum():,.0f}")
st.metric("Paid bookings", f"{len(march):,}")
st.metric("Average booking value", f"${march['amount'].mean():,.0f}")
