import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_both_revenues(kind):
    check_sql("exercises/stage1/reproduce_both.sql", """
        SELECT sum(CASE WHEN status = 'paid' THEN amount END) AS marketing_revenue,
               sum(CASE WHEN status <> 'cancelled' THEN amount END) AS sales_revenue
        FROM fct_bookings WHERE created_at >= '2026-03-01' AND created_at < '2026-04-01'""", kind)
