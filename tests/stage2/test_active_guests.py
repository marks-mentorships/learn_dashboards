import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_guests_by_month_and_quarter(kind):
    check_sql("exercises/stage2/active_guests.sql", """
        WITH b AS (SELECT * FROM fct_bookings WHERE status = 'paid' AND created_at >= '2026-01-01')
        SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests FROM b GROUP BY period
        UNION ALL SELECT '2026-Q1', count(DISTINCT user_id) FROM b""", kind)
