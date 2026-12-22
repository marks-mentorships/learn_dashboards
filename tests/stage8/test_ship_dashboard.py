import shutil

import duckdb
import pytest
import yaml

from verifier.checks import (KINDS, ROOT, charts, check_metric, db, largest_first, mark, metric, no_error, run_app,
                             scalar, widget, zero_based)

APP = "exercises/stage8/ship_dashboard.py"
METRICS = {"Paid revenue": "sum(amount)", "Paid bookings": "count(*)", "Average booking value": "avg(amount)"}


def paid(value, city, kind, extra=""):
    rule = "" if city == "All cities" else f"AND city = '{city}'"
    return scalar(f"""SELECT {value} FROM fct_bookings JOIN dim_listings USING (listing_id)
                      WHERE status = 'paid' {rule} {extra}""", kind)


def drawn(at, kind_of_mark):
    found = [(spec, data) for spec, data in charts(at) if mark(spec) == kind_of_mark]
    return found[0] if len(found) == 1 else pytest.fail(f"The page needs one {kind_of_mark} chart. Found {len(found)}.")


@pytest.mark.parametrize("kind", KINDS)
def test_every_part_follows_the_city(kind):
    at = run_app(APP, kind)
    march = "AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"
    for city in ("All cities", "Da Nang", "Hue"):
        no_error(widget(at, "selectbox", "city").select(city).run())
        for label, value in METRICS.items():
            check_metric(at, label, paid(value, city, kind, march), kind)
        _, trend = drawn(at, "line")
        if len(trend) != 15 or abs(trend["revenue"].sum() - paid("sum(amount)", city, kind)) > 1:
            pytest.fail(f"The line chart must show 15 months of paid revenue for {city}.")
        spec, bars = drawn(at, "bar")
        if abs(bars["revenue"].sum() - paid("sum(amount)", city, kind, march)) > 1:
            pytest.fail(f"The channel bars do not add up to the Paid revenue metric for {city}.")
        x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
        if (x.get("field"), y.get("field")) != ("revenue", "channel"):
            pytest.fail("In the bar chart, put revenue on x and channel on y.")
        if not zero_based(x) or not largest_first(y, bars):
            pytest.fail('Start the bars at zero and sort them, largest first: alt.Y("channel:N", sort="-x").')


def test_page():
    at = run_app(APP)
    if [t.value for t in at.title] != ["Homestay revenue"]:
        pytest.fail('Keep the title "Homestay revenue".')
    if not any("Data through 2026-03-31" in c.value for c in at.caption):
        pytest.fail('Add st.caption with "Data through" and the last booking date.')
    for m in yaml.safe_load((ROOT / "metrics" / "metrics.yml").read_text())["metrics"]:
        if metric(at, m["label"]).help != m["description"]:
            pytest.fail(f"Pass the description of {m['label']} as help=.")


def test_page_reads_the_data(tmp_path):
    copy = shutil.copy(db(), tmp_path / "late.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("DELETE FROM fct_bookings WHERE created_at > DATE '2026-03-20'")
        con.execute("UPDATE dim_listings SET city = 'Can Tho' WHERE city = 'Hue'")
    at = run_app(APP, HOMESTAY_DB=str(copy))
    if not any("Data through 2026-03-20" in c.value for c in at.caption):
        pytest.fail("Read the date in the caption from the data: the last booking date, not a typed date.")
    options = list(widget(at, "selectbox", "city").options)
    if options[0] != "All cities" or "Can Tho" not in options:
        pytest.fail('The options are "All cities" first, then the cities read from the database.')


def test_reading_order():
    order = []

    def walk(block):
        for child in block.children.values():
            if child.type in ("selectbox", "metric", "vega_lite_chart"):
                order.append(child.type)
            if hasattr(child, "children"):
                walk(child)

    at = run_app(APP)
    walk(at.main)
    if order != ["selectbox"] + ["metric"] * 3 + ["vega_lite_chart"] * 2 or [mark(s) for s, _ in charts(at)] != ["line", "bar"]:
        pytest.fail("Use this order: city filter, three metrics, line chart, bar chart.")
