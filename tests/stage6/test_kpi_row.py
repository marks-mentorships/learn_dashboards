import re

import pytest

from verifier.checks import KINDS, check_metric, run_app, scalar

APP = "exercises/stage6/kpi_row.py"
LABELS = ["Paid revenue", "Paid bookings", "Average booking value"]
MARCH = "FROM fct_bookings WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"


def test_three_columns():
    found = [[m.label for m in column.metric] for column in run_app(APP).columns]
    if found != [[label] for label in LABELS]:
        pytest.fail(f"Use st.columns(3) with one metric in each, in this order: {', '.join(LABELS)}.")


@pytest.mark.parametrize("kind", KINDS)
def test_values(kind):
    at = run_app(APP, kind)
    for label, value in zip(LABELS, ("sum(amount)", "count(*)", "avg(amount)")):
        check_metric(at, label, scalar(f"SELECT {value} {MARCH}", kind), kind)


def test_formats():
    values = {m.label: m.value for m in run_app(APP).metric}
    for label in (LABELS[0], LABELS[2]):
        if not values.get(label, "").startswith("$"):
            pytest.fail(f"{label} is money. Start the value with $.")
    if any(re.search(r"\.\d{3}", v) or re.search(r"\d{5}", v) for v in values.values()):
        pytest.fail('Format the numbers: f"{x:,.0f}" adds commas and drops the decimals.')
