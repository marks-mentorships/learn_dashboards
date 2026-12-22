import pytest

from verifier.checks import load_yaml, scalar


def answers():
    return load_yaml("exercises/stage3/find_the_branch.yml")


def test_branch():
    if str(answers().get("branch")).strip().lower() != "conversion":
        pytest.fail("`branch` is not the one that moved most. Compare the change in percent, not in units.")


def test_channel():
    if str(answers().get("channel")).strip().lower() != "social":
        pytest.fail("`channel` is not the one that moved most. Split the branch by channel for both months.")


@pytest.mark.parametrize("field, month", [("january_value", 1), ("february_value", 2)])
def test_channel_values(field, month):
    want = scalar(f"""
        SELECT (SELECT count(*) FROM fct_bookings WHERE status = 'paid' AND channel = 'social'
                  AND year(created_at) = 2026 AND month(created_at) = {month})
             / (SELECT sum(visits) FROM fct_visits WHERE channel = 'social'
                  AND year(visit_date) = 2026 AND month(visit_date) = {month})""")
    got = answers().get(field)
    if not isinstance(got, (int, float)) or abs(got - want) > 0.0002:
        pytest.fail(f"`{field}` must be paid bookings / visits for your channel, as a share with four decimals.")
