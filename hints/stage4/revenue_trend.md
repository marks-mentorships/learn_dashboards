## Hint 1

All four changes are inside the `chart = (...)` block.

## Hint 2

The letter after the colon is the type: `month:N` treats dates as names, `month:T` treats them as time. `alt.Y` takes a `title`.

## Hint 3

```python
.mark_line()
.encode(
    x=alt.X("month:T"),
    y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
)
```

Replace `TODO` in `title=` with your own sentence.
