## Hint 1

You have built every part before: the caption in this stage, the filter in Stage 5, the metrics in Stage 6, the charts in Stage 4. Add one part, press `v` to check, then add the next. The check message tells you what is still missing.

## Hint 2

Every query that depends on the city needs `{PAID}` and the parameters `[city, city]`. The three metrics and the channel bars also need `AND {MARCH}`. The monthly trend does not. The last booking date and the list of cities come from their own small queries.

## Hint 3

The two chart queries and charts:

```python
by_month = query(
    f"SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue {PAID} GROUP BY month ORDER BY month",
    [city, city],
)
st.altair_chart(alt.Chart(by_month).mark_line(point=True).encode(x="month:T", y="revenue:Q"))

by_channel = query(f"SELECT channel, sum(amount) AS revenue {PAID} AND {MARCH} GROUP BY channel", [city, city])
st.altair_chart(alt.Chart(by_channel).mark_bar().encode(x="revenue:Q", y=alt.Y("channel:N", sort="-x")))
```

Above them go the caption (`SELECT max(created_at) AS last FROM fct_bookings`), the selectbox with `key="city"`, and three `column.metric(label, value, help=help_text[label])` calls in `st.columns(3)`.
