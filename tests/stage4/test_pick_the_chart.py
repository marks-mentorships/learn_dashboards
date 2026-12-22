import pytest

from verifier.checks import load_yaml

ANSWERS = {
    "revenue_this_month": ("single number", "One value needs no axes."),
    "revenue_by_month": ("line", "This asks about change over time."),
    "revenue_by_city": ("bar", "This compares categories."),
    "channel_share_by_month": ("stacked bar", "This asks for the parts of a total in a few periods."),
    "price_and_bookings": ("scatter", "This asks how two numbers relate."),
    "booking_amounts": ("histogram", "This asks how values are spread."),
}


@pytest.mark.parametrize("request_name", ANSWERS)
def test_choice(request_name):
    got = " ".join(str(load_yaml("exercises/stage4/pick_the_chart.yml").get(request_name)).lower().split())
    want, clue = ANSWERS[request_name]
    if got != want:
        pytest.fail(f"{request_name}: {clue}")
