import pytest

from verifier.checks import KINDS, load_yaml, scalar

FIELDS = ["name", "description", "expression", "table", "filter", "time_column", "unit", "owner"]


def card():
    spec = load_yaml("exercises/stage1/metric_spec.yml")
    for field in FIELDS:
        if not str(spec.get(field) or "").strip() or "TODO" in str(spec[field]):
            pytest.fail(f"Fill in `{field}`.")
    if str(spec["filter"]).lower().startswith("where"):
        pytest.fail("Write `filter` without the word WHERE. The checker adds it.")
    return spec


def test_description_and_owner():
    spec = card()
    if spec["owner"].strip().lower() != "an":
        pytest.fail("Set `owner` to An.")
    if not all(word in spec["description"].lower() for word in ("pending", "cancelled")):
        pytest.fail("Say in `description` that pending and cancelled bookings are left out.")


@pytest.mark.parametrize("kind", KINDS)
def test_card_computes_revenue(kind):
    s = card()
    for start, end in (("2026-01-01", "2026-01-31"), ("2026-03-01", "2026-03-31")):
        window = f"BETWEEN DATE '{start}' AND DATE '{end}'"
        got = scalar(f"SELECT {s['expression']} FROM {s['table']} WHERE ({s['filter']}) AND {s['time_column']} {window}", kind)
        want = scalar(f"SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND created_at {window}", kind)
        if got != want:
            pytest.fail(f"From {start} your card gives {got}, expected {want}. Check `filter` and `time_column`.")
