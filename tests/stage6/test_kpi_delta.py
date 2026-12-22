import shutil

import duckdb
import pytest
from streamlit.proto.Metric_pb2 import Metric

from verifier.checks import KINDS, db, metric, number, run_app, scalar

APP = "exercises/stage6/kpi_delta.py"


RATE = "100.0 * count(*) FILTER (WHERE status = 'cancelled') / count(*)"


def month(value, number_):
    return f"SELECT {value} FROM fct_bookings WHERE created_at >= '2026-01-01' AND month(created_at) = {number_}"


def check_delta(at, label, want, up_is_good, unit):
    element = metric(at, label)
    if not element.delta:
        pytest.fail(f"{label} has no delta. It is the third argument of st.metric.")
    if not element.delta.startswith(("+", "-")) or unit.strip() not in element.delta:
        pytest.fail(f"The delta of {label} is {element.delta}. Write it with a sign and the unit {unit}, such as {want:+.1f}{unit}.")
    if abs(number(element.delta) - want) > 0.051:
        pytest.fail(f"The delta of {label} is {element.delta}, expected {want:+.1f}.")
    good = (want > 0) == up_is_good
    if element.proto.color != (Metric.MetricColor.GREEN if good else Metric.MetricColor.RED):
        pytest.fail(f'{label} has the wrong delta color. Use delta_color="inverse" only where up is bad.')


@pytest.mark.parametrize("kind", KINDS)
def test_revenue_delta(kind):
    paid = "sum(amount) FILTER (WHERE status = 'paid')"
    want = 100 * (scalar(month(paid, 3), kind) / scalar(month(paid, 2), kind) - 1)
    check_delta(run_app(APP, kind), "Paid revenue", want, True, "%")


@pytest.mark.parametrize("kind", KINDS)
def test_cancellation_delta(kind):
    check_delta(run_app(APP, kind), "Cancellation rate", scalar(month(RATE, 3), kind) - scalar(month(RATE, 2), kind), False, " pp")


def test_more_cancellations_are_red(tmp_path):
    copy = shutil.copy(db(), tmp_path / "bad_march.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("UPDATE fct_bookings SET status = 'cancelled' WHERE created_at >= '2026-03-01' AND booking_id % 5 = 0")
        march, february = (con.execute(month(RATE, n)).fetchone()[0] for n in (3, 2))
    check_delta(run_app(APP, HOMESTAY_DB=str(copy)), "Cancellation rate", march - february, False, " pp")
