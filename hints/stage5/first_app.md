## Hint 1

Do it in two steps. First fix the query: it must count paid bookings only, and the largest city must come first. Then add one `st.` call for each of the three things on the list, below the query.

## Hint 2

In SQL, the paid rule tests `status`, and `ORDER BY ... DESC` sorts largest first. For the total, sum the `revenue` column of `by_city`. The format `f"${total:,.0f}"` turns 1200000.0 into `$1,200,000`. The table call is `st.dataframe(by_city)`.

## Hint 3

Replace the TODO condition with `status = 'paid' AND created_at BETWEEN ...` and add `ORDER BY revenue DESC` after `GROUP BY city`. Then:

```python
st.title("Homestay revenue")
st.metric("Paid revenue", f"${by_city['revenue'].sum():,.0f}")
st.dataframe(by_city, hide_index=True)
```
