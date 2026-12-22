## Hint 1

`st.selectbox` returns the chosen text. Store it in `city` before the query runs. Then the query needs one rule that uses it.

## Hint 2

The options are `"All cities"` followed by the list `cities`: write `["All cities", *cities]`. In the SQL, one rule with two `?` marks can let every row through for `All cities` and only one city otherwise. The lesson shows it for channels.

## Hint 3

```python
city = st.selectbox("City", ["All cities", *cities], key="city")
```

In the query, replace the TODO line with `AND (? = 'All cities' OR city = ?)`, and pass `[city, city]` as the second argument of `query()`.
