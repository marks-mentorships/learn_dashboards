-- The team tried four tools (the names are made up) and gave each a score from 0 to 3
-- on each of the five questions.
--   tool_scores    tool, question, score
--   tool_weights   question, weight
--
-- Return tool and total (the sum of score * weight), best tool first.
-- modeling_layer is a must-have: leave out every tool that scored 0 on it.
--
-- Run it:  python run_sql.py exercises/stage9/score_tools.sql
-- Check it: save, then press v in the course tab.

SELECT tool, sum(score) AS total  -- TODO: use the weights
FROM tool_scores
GROUP BY tool;
