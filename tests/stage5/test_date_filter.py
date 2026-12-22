from datetime import date

import pytest

from verifier.checks import KINDS, check_metric, no_error, run_app, scalar, widget

APP = "exercises/stage5/date_filter.py"
HUE = """SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
         WHERE status = 'paid' AND city = 'Hue'"""


def only_a_note(at, words):
    if len(at.metric) or [words in i.value for i in at.info] != [True]:
        shown = f"a metric that shows {at.metric[0].value}" if len(at.metric) else f"{len(at.info)} st.info messages"
        pytest.fail(f'Show only st.info("{words} ...") in this case. The app shows {shown}.')


@pytest.mark.parametrize("kind", KINDS)
def test_ranges(kind):
    at = run_app(APP, kind)
    check_metric(at, "Paid revenue", scalar(HUE, kind), kind)
    no_error(widget(at, "date_input", "dates").set_value((date(2026, 3, 1), date(2026, 3, 31))).run())
    check_metric(at, "Paid revenue", scalar(f"{HUE} AND created_at BETWEEN '2026-03-01' AND '2026-03-31'", kind), kind)


def test_one_date_chosen():
    at = run_app(APP)
    only_a_note(no_error(widget(at, "date_input", "dates").set_value((date(2026, 3, 1),)).run()), "Choose a start")


@pytest.mark.parametrize("kind", KINDS)
def test_day_without_bookings(kind):
    quiet = scalar("""SELECT min(visit_date) FROM fct_visits WHERE visit_date NOT IN (
        SELECT created_at FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND city = 'Hue')""", kind)
    at = run_app(APP, kind)
    only_a_note(no_error(widget(at, "date_input", "dates").set_value((quiet, quiet)).run()), "No paid bookings")
