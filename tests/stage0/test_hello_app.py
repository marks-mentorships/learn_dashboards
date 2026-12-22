import pytest

from verifier.checks import check_metric, run_app, scalar

APP = "exercises/stage0/hello_app.py"


def test_title():
    at = run_app(APP)
    if [t.value.strip() for t in at.title] != ["Homestay"]:
        pytest.fail('Add one title: st.title("Homestay").')


def test_listings_metric():
    check_metric(run_app(APP), "Listings", scalar("SELECT count(*) FROM dim_listings"))
