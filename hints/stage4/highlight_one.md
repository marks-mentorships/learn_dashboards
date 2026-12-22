## Hint 1

Color now answers one question: is this Da Nang or not?

## Hint 2

`alt.when(test).then(alt.value("...")).otherwise(alt.value("..."))` picks one of two fixed colors. The test compares `alt.datum.city` with a name.

## Hint 3

```python
detail="city:N",
color=alt.when(alt.datum.city == "Da Nang").then(alt.value("#6d28d9")).otherwise(alt.value("lightgray")),
```
