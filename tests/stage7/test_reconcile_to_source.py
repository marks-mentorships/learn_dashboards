import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_wrong_days(kind):
    check_sql("exercises/stage7/reconcile_to_source.sql", """
        WITH s AS (SELECT created_at AS day, sum(amount) AS source_revenue
                   FROM fct_bookings WHERE status = 'paid' AND created_at >= '2026-01-01' GROUP BY created_at)
        SELECT s.day, source_revenue, d.revenue AS dashboard_revenue
        FROM s LEFT JOIN dash_daily_revenue d ON d.day = s.day
        WHERE d.revenue IS NULL OR d.revenue <> source_revenue""", kind)
