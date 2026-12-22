"""Your final dashboard: paid revenue for Linh.

Run it: streamlit run exercises/stage8/ship_dashboard.py
The helpers are ready. Build the page in this order:
1. st.title("Homestay revenue"), then st.caption("Data through ...") with the last booking date.
2. A selectbox with key="city": "All cities" first, then the cities from the database.
3. Three metrics for March 2026 and the chosen city: Paid revenue, Paid bookings, Average booking value.
   Each has its description from metrics.yml as help=.
4. A line chart of paid revenue by month for the chosen city (15 months; columns month and revenue).
5. A bar chart of March 2026 paid revenue by channel for the chosen city (columns channel and revenue),
   revenue on x and channel on y, starting at zero, largest first.
   The bars must add up to the Paid revenue metric.
"""

import os
from pathlib import Path

import altair as alt
import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")
MARCH = "created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'"
# One definition for the whole page. Every query below reads from it.
PAID = """
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND (? = 'All cities' OR city = ?)
"""


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


help_text = {m["label"]: m["description"] for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

st.title("Homestay revenue")
# TODO: the rest of the page. Example of a query on the shared definition:
# march = query(f"SELECT sum(amount) AS revenue, count(*) AS bookings {PAID} AND {MARCH}", [city, city]).iloc[0]
