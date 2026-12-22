## Hint 1

`st.columns(3)` returns three columns. Call `.metric` on each one instead of on `st`.

## Hint 2

`revenue, bookings, value = st.columns(3)` names them. The third number is revenue divided by bookings. Format money as `f"${x:,.0f}"` and counts as `f"{x:,.0f}"`.

## Hint 3

```python
revenue, bookings, value = st.columns(3)
revenue.metric("Paid revenue", f"${march['revenue']:,.0f}")
```

Do the same for `bookings`. The third one is:

```python
value.metric("Average booking value", f"${march['revenue'] / march['bookings']:,.0f}")
```
