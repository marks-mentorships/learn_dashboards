"""Your first Streamlit page.

1. In your second tab, run:  streamlit run exercises/stage0/hello_app.py
   A browser tab opens. If it does not, open http://localhost:8501 yourself.
2. Add a page title with st.title: Homestay
3. Add a metric with st.metric. Label: Listings. Value: the variable `listings`.
4. Save the file. In the browser, choose Rerun. Press Ctrl + C in the terminal to stop the app.
5. Press v in the course tab to check your work.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")  # the checker sets HOMESTAY_DB

with duckdb.connect(DB, read_only=True) as con:
    listings = con.execute("SELECT count(*) FROM dim_listings").fetchone()[0]

# TODO: the title

# TODO: the metric
