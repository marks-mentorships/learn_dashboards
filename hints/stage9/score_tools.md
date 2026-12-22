## Hint 1

There are three steps: join the weights, remove the tools that fail the must-have, sort. To see your result, run `python run_sql.py exercises/stage9/score_tools.sql`. Press `v` to check it.

## Hint 2

A `WHERE` on `question` removes one row of a tool, not the whole tool. Find the names of the tools to drop with a subquery, then leave those names out.

## Hint 3

Join `tool_weights` with `USING (question)`, total `sum(score * weight) AS total`, sort with `ORDER BY total DESC`, and filter with:

```sql
WHERE tool NOT IN (SELECT tool FROM tool_scores WHERE question = 'modeling_layer' AND score = 0)
```
