import pytest

from verifier.checks import KINDS, charts, check_metric, mark, no_error, run_app, scalar, widget

APP = "exercises/stage6/one_page.py"


@pytest.mark.parametrize("kind", KINDS)
def test_bars_add_up_to_the_kpi(kind):
    at = run_app(APP, kind)
    for month in ("2026-03", "2025-12"):
        no_error(widget(at, "selectbox", "month").select(month).run())
        want = scalar(f"SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = '{month}'", kind)
        check_metric(at, "Paid revenue", want, kind)
        total = sum(data["revenue"].sum() for spec, data in charts(at) if mark(spec) == "bar")
        if abs(total - want) > 1:
            pytest.fail(f"For {month} the city bars add up to {total:,.0f}, but the KPI is {want:,.0f}.")


def test_reading_order():
    at = run_app(APP)
    kinds = [e.type for e in at.main if e.type in ("selectbox", "metric", "vega_lite_chart")]
    if kinds != ["selectbox", "metric", "vega_lite_chart", "vega_lite_chart"] or [mark(s) for s, _ in charts(at)] != ["line", "bar"]:
        pytest.fail("Use this order on the page: month filter, metric, line chart, bar chart.")
