import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
rule = "" if city == "All cities" else f"AND city = '{city}'"
result = query(f"""
    SELECT sum(amount) AS revenue FROM fct_bookings JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31' {rule}
""")
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
