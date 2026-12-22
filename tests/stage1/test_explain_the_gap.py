import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_gap_by_status(kind):
    check_sql("exercises/stage1/explain_the_gap.sql", """
        SELECT status, sum(amount) AS amount, status = 'paid' AS in_marketing, status <> 'cancelled' AS in_sales
        FROM fct_bookings WHERE created_at >= '2026-03-01' AND created_at < '2026-04-01' GROUP BY status""", kind)
