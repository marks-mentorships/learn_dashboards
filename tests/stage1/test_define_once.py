import pytest

from verifier.checks import KINDS, check_sql, scalar


@pytest.mark.parametrize("kind", KINDS)
def test_view_holds_paid_revenue(kind):
    check_sql("exercises/stage1/define_once.sql", """
        SELECT created_at AS day, city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid' GROUP BY ALL""",
              kind, then="SELECT * FROM metric_daily_revenue")
    if not scalar("SELECT count(*) FROM duckdb_views() WHERE view_name = 'metric_daily_revenue'", kind):
        pytest.fail("Create metric_daily_revenue as a view: CREATE OR REPLACE VIEW ... AS SELECT ...")
