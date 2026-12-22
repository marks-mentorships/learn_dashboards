import pytest
from streamlit.proto.Metric_pb2 import Metric

from verifier.checks import KINDS, metric, number, run_app, scalar

APP = "exercises/stage6/kpi_delta.py"


def month(value, number_, kind):
    return scalar(f"SELECT {value} FROM fct_bookings WHERE created_at >= '2026-01-01' AND month(created_at) = {number_}", kind)


def check_delta(at, label, want, up_is_good, kind):
    element = metric(at, label)
    if not element.delta:
        pytest.fail(f"{label} has no delta. It is the third argument of st.metric.")
    if abs(number(element.delta) - want) > 0.051:
        pytest.fail(f"The delta of {label} is {element.delta}, expected {want:+.1f}.")
    good = (want > 0) == up_is_good
    if element.proto.color != (Metric.MetricColor.GREEN if good else Metric.MetricColor.RED):
        pytest.fail(f'{label} has the wrong delta color. Use delta_color="inverse" only where up is bad.')


@pytest.mark.parametrize("kind", KINDS)
def test_revenue_delta(kind):
    paid = "sum(amount) FILTER (WHERE status = 'paid')"
    check_delta(run_app(APP, kind), "Paid revenue", 100 * (month(paid, 3, kind) / month(paid, 2, kind) - 1), True, kind)


@pytest.mark.parametrize("kind", KINDS)
def test_cancellation_delta(kind):
    rate = "100.0 * count(*) FILTER (WHERE status = 'cancelled') / count(*)"
    check_delta(run_app(APP, kind), "Cancellation rate", month(rate, 3, kind) - month(rate, 2, kind), False, kind)
