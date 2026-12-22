import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_view_holds_paid_revenue(kind):
    check_sql("exercises/stage1/define_once.sql", """
        SELECT created_at AS day, city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid' GROUP BY ALL""",
              kind, then="SELECT * FROM metric_daily_revenue")
