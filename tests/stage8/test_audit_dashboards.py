import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_actions(kind):
    check_sql("exercises/stage8/audit_dashboards.sql", """
        SELECT dashboard_id, title, if(views_90d = 0, 'retire', if(owner IS NULL, 'find owner', 'keep')) AS action
        FROM dashboard_catalog""", kind)
