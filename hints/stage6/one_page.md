## Hint 1

Compare the two `WHERE` clauses. The city query breaks the paid rule and ignores the chosen month.

## Hint 2

`strftime(created_at, '%Y-%m') = ?` keeps one month, with `[month]` as the parameters of `query`. The page order is the order of the `st.` calls. `by_city` needs `month`, so the select box must come before it.

## Hint 3

The end of the city query becomes:

```python
    WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = ?
    GROUP BY city
""", [month])
```

Then move the two `revenue` / `st.metric` lines above the charts, and the line chart above the bar chart.
