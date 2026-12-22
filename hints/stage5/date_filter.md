## Hint 1

`dates` is a tuple. While the reader is still choosing, it holds one date. Look at its length before you unpack it. The second case happens after the query: what comes back when there is nothing to add up?

## Hint 2

`st.stop()` ends the run at that line, so nothing below it is drawn. A sum over no rows arrives as `nan`, and `pd.isna(revenue)` is true for it. You need `import pandas as pd`. Draw the metric only in the other case.

## Hint 3

Put this before `start, end = dates`:

```python
if len(dates) != 2:
    st.info("Choose a start and an end date.")
    st.stop()
```

Then replace the last line with an `if pd.isna(revenue):` that shows `st.info("No paid bookings in this period.")`, and an `else:` that shows the metric.
