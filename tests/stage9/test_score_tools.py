import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_ranking(kind):
    check_sql("exercises/stage9/score_tools.sql", """
        SELECT tool, sum(score * weight) AS total FROM tool_scores JOIN tool_weights USING (question)
        GROUP BY tool HAVING min(score) FILTER (WHERE question = 'modeling_layer') > 0 ORDER BY total DESC""",
              kind, ordered=True)
