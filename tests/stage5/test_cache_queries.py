import ast

import duckdb
import pytest

from verifier.checks import ROOT, check_metric, no_error, run_app, scalar, widget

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
    tree = ast.parse((ROOT / APP).read_text())
    limits = [ast.unparse(k.value) for node in ast.walk(tree) if isinstance(node, ast.Call)
              and ast.unparse(node.func).endswith("cache_data") for k in node.keywords if k.arg == "ttl"]
    allowed = ("600", "600.0", "60 * 10", "10 * 60", "'10m'", "'600s'", "'10min'", "'10 minutes'")
    if not any(limit in allowed or limit.endswith("timedelta(minutes=10)") for limit in limits):
        pytest.fail("Give the cache a limit of 10 minutes: @st.cache_data(ttl=600).")
