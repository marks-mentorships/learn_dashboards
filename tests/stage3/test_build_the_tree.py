import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_tree_by_month(kind):
    check_sql("exercises/stage3/build_the_tree.sql", """
        WITH s AS (SELECT date_trunc('month', created_at) AS month, count(*) AS n, sum(amount) AS revenue
                   FROM fct_bookings WHERE status = 'paid' GROUP BY month),
             t AS (SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits FROM fct_visits GROUP BY month)
        SELECT month, visits, n / visits AS conversion, revenue / n AS avg_booking_value, revenue
        FROM s JOIN t USING (month) WHERE month >= '2026-01-01'""", kind)
