## Hint 1

The descriptions are already loaded. `definitions` maps each label to that metric's entry from `metrics.yml`. You only have to show what is in it.

## Hint 2

Inside the `for` loop, `label` is the key into `definitions`. Pass that entry's `description` as `help=`. For the panel, write `with st.expander("Definitions"):` and loop over `definitions.values()` inside it.

## Hint 3

Change the `column.metric` line, and add the expander below the loop:

```python
    column.metric(label, value, help=definitions[label]["description"])

with st.expander("Definitions"):
    for metric in definitions.values():
        st.markdown(f"**{metric['label']}**: {metric['description']} Owner: {metric['owner']}")
```
