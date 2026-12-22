import pytest

from verifier.checks import KINDS, mark, one_chart, run_app, zero_based

APP = "exercises/stage4/ranked_bars.py"


def bars(kind="course"):
    spec, data = one_chart(run_app(APP, kind))
    if mark(spec) != "bar":
        pytest.fail("Keep mark_bar. This chart compares categories.")
    x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
    if (x.get("field"), y.get("field")) != ("revenue", "city"):
        pytest.fail("Put revenue on x and city on y.")
    return x, y, data


def test_bars_start_at_zero():
    x, _, _ = bars()
    if not zero_based(x):
        pytest.fail("Bars must start at zero. Remove the scale from the revenue axis.")


@pytest.mark.parametrize("kind", KINDS)
def test_largest_city_first(kind):
    _, y, data = bars(kind)
    ranked = data.sort_values("revenue", ascending=False)["city"].tolist()
    sort = y.get("sort")
    by_field = isinstance(sort, dict) and (sort.get("field"), sort.get("order")) == ("revenue", "descending")
    # sort=None keeps the row order, so it passes only when the rows are already ranked
    rows_ranked = "sort" in y and sort is None and data["city"].tolist() == ranked
    if not (sort == "-x" or by_field or sort == ranked or rows_ranked):
        pytest.fail('Sort the cities by revenue, largest first: alt.Y("city:N", sort="-x"). '
                    "By default Altair sorts names by the alphabet.")
