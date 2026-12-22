## Hint 1

Streamlit can store what a function returns. You change one thing, just above `def query`. The rest of the file stays as it is.

## Hint 2

A decorator is a line that starts with `@`, written directly above a function. The one you need is `st.cache_data`. It takes `ttl` in seconds. Work out how many seconds 10 minutes is.

## Hint 3

```python
@st.cache_data(ttl=600)
def query(sql, params=None):
```
