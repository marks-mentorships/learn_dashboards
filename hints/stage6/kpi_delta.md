## Hint 1

The delta is the third argument of `metric`, after the label and the value. It can be text. Both deltas compare March with February.

## Hint 2

In a format string, `+` always writes the sign: `f"{growth:+.1%}"`, where `growth` is March divided by February, minus 1. For points, subtract the two rates and multiply by 100. Then think about which metric is bad when it goes up.

## Hint 3

```python
growth = march["revenue"] / february["revenue"] - 1
points = 100 * (march["cancellation_rate"] - february["cancellation_rate"])
```

Pass `f"{growth:+.1%}"` as the third argument for revenue. For the cancellation metric, the last two arguments are:

```python
f"{points:+.1f} pp", delta_color="inverse"
```
