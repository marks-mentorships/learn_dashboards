SELECT tool, sum(score * weight) AS total
FROM tool_scores JOIN tool_weights USING (question)
WHERE NOT (question = 'modeling_layer' AND score = 0)
GROUP BY tool ORDER BY total DESC;
