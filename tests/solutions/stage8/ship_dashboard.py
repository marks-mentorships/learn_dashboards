import os
from pathlib import Path

import altair as alt
import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")
MARCH = "created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'"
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
last = query("SELECT max(created_at) AS last FROM fct_bookings")["last"][0]
st.caption(f"Data through {last:%Y-%m-%d}")

cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")

march = query(f"SELECT sum(amount) AS revenue, count(*) AS bookings {PAID} AND {MARCH}", [city, city]).iloc[0]
values = {
    "Paid revenue": f"${march['revenue']:,.0f}",
    "Paid bookings": f"{march['bookings']:,.0f}",
    "Average booking value": f"${march['revenue'] / march['bookings']:,.0f}",
}
for column, (label, value) in zip(st.columns(3), values.items()):
    column.metric(label, value, help=help_text[label])

by_month = query(
    f"SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue {PAID} GROUP BY month ORDER BY month",
    [city, city],
)
st.altair_chart(
    alt.Chart(by_month, title=f"Paid revenue by month: {city}")
    .mark_line(point=True)
    .encode(x=alt.X("month:T", title=None), y=alt.Y("revenue:Q", title="Paid revenue (USD)"))
)

by_channel = query(f"SELECT channel, sum(amount) AS revenue {PAID} AND {MARCH} GROUP BY channel", [city, city])
st.altair_chart(
    alt.Chart(by_channel, title=f"Paid revenue by channel, March 2026: {city}")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="Paid revenue (USD)"), y=alt.Y("channel:N", sort="-x", title=None))
)
