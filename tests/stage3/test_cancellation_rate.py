import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_cancellation_rate(kind):
    check_sql("exercises/stage3/cancellation_rate.sql", """
        SELECT date_trunc('month', created_at) AS month, count(*) AS bookings,
               sum((status = 'cancelled')::INT) AS cancelled,
               avg((status = 'cancelled')::INT) AS cancellation_rate,
               avg((status = 'cancelled')::INT) > 0.08 AS over_limit
        FROM fct_bookings GROUP BY month""", kind)
