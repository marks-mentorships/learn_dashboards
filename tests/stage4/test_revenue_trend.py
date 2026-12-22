import pytest

from verifier.checks import has_text, mark, one_chart, run_app

APP = "exercises/stage4/revenue_trend.py"


def test_line_over_time():
    spec, data = one_chart(run_app(APP))
    if mark(spec) != "line":
        pytest.fail(f"Use mark_line for a trend. The chart uses {mark(spec)}.")
    x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
    if (x.get("field"), x.get("type")) != ("month", "temporal"):
        pytest.fail('Put the time field on x: alt.X("month:T").')
    if (y.get("field"), y.get("type")) != ("revenue", "quantitative"):
        pytest.fail('Put the number on y: alt.Y("revenue:Q").')
    if len(data) != 15:
        pytest.fail(f"The chart must show all 15 months. It has {len(data)} rows.")


def test_titles():
    spec, _ = one_chart(run_app(APP))
    if not has_text(spec.get("title")):
        pytest.fail("Write a chart title that says what the reader sees.")
    y = spec["encoding"].get("y", {})
    if "USD" not in str(y.get("title") or (y.get("axis") or {}).get("title")):
        pytest.fail('Give the y axis a title with the unit: title="Paid revenue (USD)".')
