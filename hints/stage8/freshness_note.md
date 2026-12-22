## Hint 1

The file already reads one value from the database, but the page does not show it. Look at what `data_through` holds, and put it in the caption. The warning needs one more thing: how old that date is.

## Hint 2

`data_through` and `TODAY` are both dates. Subtracting one date from another gives a duration, and its `.days` is a whole number. Show `st.warning` only when that number is more than 2.

## Hint 3

Replace the `st.caption` line with this:

```python
st.caption(f"Data through {data_through}")
age = (TODAY - data_through).days
if age > 2:
    st.warning(f"The data is {age} days old.")
```
