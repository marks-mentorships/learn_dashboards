import shutil

import duckdb
import pytest

from verifier.checks import check_metric, db, metric, number, run_app, scalar

APP = "exercises/stage0/hello_app.py"


def test_title():
    at = run_app(APP)
    if [t.value.strip() for t in at.title] != ["Homestay"]:
        pytest.fail('Add one title: st.title("Homestay").')


def test_listings_metric():
    check_metric(run_app(APP), "Listings", scalar("SELECT count(*) FROM dim_listings"))


def test_number_comes_from_the_database(tmp_path):
    copy = shutil.copy(db(), tmp_path / "fewer.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("DELETE FROM dim_listings WHERE listing_id > 90")
    if number(metric(run_app(APP, HOMESTAY_DB=str(copy)), "Listings").value) != 90:
        pytest.fail("Pass the variable `listings` as the value, not a typed number.")
