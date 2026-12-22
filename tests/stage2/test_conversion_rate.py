import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_daily_conversion_by_channel(kind):
    check_sql("exercises/stage2/conversion_rate.sql", """
        SELECT visit_date, v.channel, visits, count(b.booking_id) AS paid_bookings,
               CASE WHEN visits > 0 THEN count(b.booking_id) / visits END AS conversion
        FROM fct_visits v LEFT JOIN fct_bookings b
          ON b.created_at = v.visit_date AND b.channel = v.channel AND b.status = 'paid'
        WHERE visit_date BETWEEN '2026-03-02' AND '2026-03-08' GROUP BY visit_date, v.channel, visits""", kind)
