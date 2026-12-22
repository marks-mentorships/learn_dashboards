## Hint 1

Run the file first: `python run_sql.py exercises/stage8/audit_dashboards.sql`. Every row says `keep`. Look at how the query tests for a missing owner. Then count the actions in the comment and the actions in the query.

## Hint 2

`= NULL` is never true in SQL, so use `IS NULL`. `CASE` stops at the first `WHEN` that is true. A dashboard that nobody opened is retired even when it has no owner, so think about which rule comes first.

## Hint 3

The `CASE` needs these lines:

```sql
    CASE
        WHEN views_90d = 0 THEN 'retire'
        WHEN owner IS NULL THEN 'find owner'
        ELSE 'keep'
    END AS action
```
