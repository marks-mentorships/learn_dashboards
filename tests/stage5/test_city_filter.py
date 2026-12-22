import shutil

import duckdb
import pytest

from verifier.checks import KINDS, check_metric, db, no_error, run_app, scalar, widget

APP = "exercises/stage5/city_filter.py"
MARCH = """SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
           WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"""


def test_options():
    names = ["Da Lat", "Da Nang", "Hanoi", "Ho Chi Minh City", "Hoi An", "Hue"]
    if list(widget(run_app(APP), "selectbox", "city").options) != ["All cities", *names]:
        pytest.fail("The options must be All cities, then every city in alphabetical order.")


@pytest.mark.parametrize("kind", KINDS)
def test_metric_follows_the_city(kind):
    at = run_app(APP, kind)
    check_metric(at, "Paid revenue", scalar(MARCH, kind), kind)
    for city in ("Hanoi", "Hue"):
        no_error(widget(at, "selectbox", "city").select(city).run())
        check_metric(at, "Paid revenue", scalar(f"{MARCH} AND city = '{city}'", kind), kind)


def test_a_new_city_with_a_quote(tmp_path):
    name = "Vung Tau's Coast"
    copy = shutil.copy(db(), tmp_path / "new_city.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("UPDATE dim_listings SET city = ? WHERE city = 'Hue'", [name])
    at = run_app(APP, HOMESTAY_DB=str(copy))
    box = widget(at, "selectbox", "city")
    if name not in box.options:
        pytest.fail("Read the cities from the database, so that a new city appears by itself.")
    if box.select(name).run().exception:
        pytest.fail("A city name with a quote breaks the query. Pass the city as a parameter (?).")
    check_metric(at, "Paid revenue", scalar(f"{MARCH} AND city = 'Hue'"))
