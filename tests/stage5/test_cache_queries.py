import duckdb
import pytest
from streamlit.runtime.caching.cache_data_api import _data_caches

from verifier.checks import check_metric, no_error, run_app, scalar, widget

APP = "exercises/stage5/cache_queries.py"
MARCH = """SELECT count(*) FROM fct_bookings JOIN dim_listings USING (listing_id)
           WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"""


def test_same_question_is_not_asked_twice(monkeypatch):
    all_cities, hanoi = scalar(MARCH), scalar(f"{MARCH} AND city = 'Hanoi'")
    calls, connect = [], duckdb.connect
    monkeypatch.setattr(duckdb, "connect", lambda *a, **k: calls.append(1) or connect(*a, **k))
    at = run_app(APP)
    check_metric(at, "Paid bookings", all_cities)
    no_error(widget(at, "selectbox", "city").select("Hanoi").run())
    check_metric(at, "Paid bookings", hanoi)
    calls.clear()
    no_error(widget(at, "selectbox", "city").select("All cities").run())
    check_metric(at, "Paid bookings", all_cities)
    if calls:
        pytest.fail(f"Going back to All cities sent {len(calls)} more queries. Put @st.cache_data above `query`.")


def test_ten_minute_limit():
    run_app(APP)
    limits = [cache.fresh_ttl_seconds for caches in _data_caches._function_caches.values() for cache in caches.values()]
    if limits != [600]:
        pytest.fail("Give the cache a limit of 10 minutes: @st.cache_data(ttl=600).")
