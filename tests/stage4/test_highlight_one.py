import pytest

from verifier.checks import mark, one_chart, run_app

APP = "exercises/stage4/highlight_one.py"


def encoding():
    spec, _ = one_chart(run_app(APP))
    if mark(spec) != "line":
        pytest.fail("Keep mark_line. This chart shows change over time.")
    return spec["encoding"]


def test_one_line_for_each_city():
    detail = encoding().get("detail") or {}
    if "city" not in [d.get("field") for d in (detail if isinstance(detail, list) else [detail])]:
        pytest.fail('Add detail="city:N", or Altair joins all cities into one line.')


def test_only_da_nang_has_a_color():
    color = encoding().get("color") or {}
    condition = color.get("condition") or {}
    condition = condition[0] if isinstance(condition, list) else condition
    test = str(condition.get("test"))
    if "Da Nang" not in test or not condition.get("value") or not color.get("value"):
        pytest.fail("Give Da Nang its own color with alt.when(alt.datum.city == \"Da Nang\").")
    da_nang, others = condition["value"], color["value"]
    if (test.count("!") + test.count("'not'")) % 2:  # the test picks the other cities
        da_nang, others = others, da_nang
    gray = ("lightgray", "lightgrey", "#d3d3d3")
    if others.lower() not in gray or da_nang.lower() in gray:
        pytest.fail("Draw the other five cities in lightgray, and Da Nang in one strong color.")
