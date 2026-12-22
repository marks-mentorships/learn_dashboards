import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_quarter_abv_by_city(kind):
    check_sql("exercises/stage2/average_booking_value.sql", """
        SELECT city, count(*) AS paid_bookings, sum(amount) AS revenue, avg(amount) AS avg_booking_value
        FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN '2026-01-01' AND '2026-03-31' GROUP BY city""", kind, tol=0.0051)
