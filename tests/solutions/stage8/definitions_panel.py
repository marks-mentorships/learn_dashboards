import os
from pathlib import Path

import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")

definitions = {m["label"]: m for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

with duckdb.connect(DB, read_only=True) as con:
    revenue, bookings = con.execute("""
        SELECT sum(amount), count(*)
        FROM fct_bookings
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    """).fetchone()

values = {
    "Paid revenue": f"${revenue:,.0f}",
    "Paid bookings": f"{bookings:,}",
    "Average booking value": f"${revenue / bookings:,.0f}",
}

st.title("March 2026")
for column, (label, value) in zip(st.columns(3), values.items()):
    column.metric(label, value, help=definitions[label]["description"])

with st.expander("Definitions"):
    for metric in definitions.values():
        st.markdown(f"**{metric['label']}**: {metric['description']} Owner: {metric['owner']}")
