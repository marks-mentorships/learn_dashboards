## Hint 1

Swap the two encodings first, then look at the scale, then at the order.

## Hint 2

Without a `scale`, Altair starts bars at zero. An `ORDER BY` in the query does not help: Altair sorts names itself unless you pass `sort`.

## Hint 3

```python
x=alt.X("revenue:Q", title="Paid revenue (USD)"),
y=alt.Y("city:N", title=None, sort="-x"),
```
