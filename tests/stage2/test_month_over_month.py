import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_monthly_change(kind):
    check_sql("exercises/stage2/month_over_month.sql", """
        WITH m AS (SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
                   FROM fct_bookings WHERE status = 'paid' GROUP BY month)
        SELECT t.month, t.revenue, p.revenue AS previous, (t.revenue / p.revenue - 1) * 100 AS change_pct
        FROM m t LEFT JOIN m p ON p.month = t.month - INTERVAL 1 MONTH ORDER BY t.month""",
              kind, ordered=True, tol=0.051)
