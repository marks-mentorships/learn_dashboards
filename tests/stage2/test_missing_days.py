import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_every_day_has_a_row(kind):
    check_sql("exercises/stage2/missing_days.sql", """
        SELECT d.day, coalesce((SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
                                WHERE status = 'paid' AND city = 'Hue' AND created_at = d.day), 0) AS revenue
        FROM (SELECT DISTINCT visit_date AS day FROM fct_visits WHERE visit_date >= '2026-01-01') d""", kind)
