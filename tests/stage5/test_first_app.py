import pytest

from verifier.checks import KINDS, check_metric, run_app, scalar

APP = "exercises/stage5/first_app.py"
MARCH = "SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"


def test_title():
    if [t.value.strip() for t in run_app(APP).title] != ["Homestay revenue"]:
        pytest.fail('Add st.title("Homestay revenue").')


@pytest.mark.parametrize("kind", KINDS)
def test_paid_revenue(kind):
    check_metric(run_app(APP, kind), "Paid revenue", scalar(MARCH, kind), kind)


@pytest.mark.parametrize("kind", KINDS)
def test_table(kind):
    tables = run_app(APP, kind).dataframe
    if len(tables) != 1 or not {"city", "revenue"} <= set(tables[0].value.columns):
        pytest.fail("Show one st.dataframe with the columns city and revenue.")
    revenue = tables[0].value["revenue"].tolist()
    if len(revenue) != 6 or abs(sum(revenue) - scalar(MARCH, kind)) > 1:
        pytest.fail("The table must have six cities whose revenue adds up to the metric.")
    if revenue != sorted(revenue, reverse=True):
        pytest.fail("Sort the table by revenue, largest first.")
