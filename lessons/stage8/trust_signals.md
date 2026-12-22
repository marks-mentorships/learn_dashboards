# What readers need to see

Linh opens the dashboard when An is not there. She has three questions. How new is this? What does this number mean? Who do I ask? Put the answers on the page.

![A browser page titled Homestay revenue answers three questions: the caption "Data through 2026-03-31" says how new the data is, a tooltip on Paid bookings says what the number means, and the Definitions panel names An as the owner.](../../images/stage8/trust_signals/01_three_questions.png)

## Freshness

**Freshness** is how recent the data on the page is. Two notes look alike and mean different things:

| Note | What it really says |
|---|---|
| Updated at 05:10 | A job ran at 05:10. It may have loaded nothing new. |
| Data through 2026-03-31 | The last booking on the page is from 2026-03-31. |

Show the second one. Read the date from the data itself:

```sql
SELECT max(created_at) AS data_through FROM fct_bookings;
```

```text
┌──────────────┐
│ data_through │
│     date     │
├──────────────┤
│ 2026-03-31   │
└──────────────┘
```

## Warn when it is old

A reader may not notice an old date. So the page should warn them with `st.warning`.

Choose the limit from how often the data loads. This course uses **more than 2 days**. Data that is 1 or 2 days old gets no warning. Data that is 3 days old does.

The practice data ends in March 2026, so the course apps do not ask the clock for today. They use 2026-04-01, unless you set `HOMESTAY_TODAY`.

## Definitions on the page

A **metric definition** says how to compute a metric the same way twice, including which rows it counts. This course keeps every definition in one file, `metrics/metrics.yml`. The page reads it, so an edit to the file changes the page.

You have two places to show a definition:

- `help=` on `st.metric` adds a small question mark beside the label. The text appears when the reader points at it.
- `st.expander` is a box that the reader opens with a click. It holds longer text, such as the full list of definitions.

### Worked example

This is one entry of `metrics/metrics.yml`:

```yaml
  - label: Paid bookings
    description: Number of bookings with status paid, by booking date.
    owner: An
    unit: bookings
```

The `description` becomes the tooltip. Written by hand, for one metric, it looks like this:

```python
st.metric("Paid bookings", "2,779", help="Number of bookings with status paid, by booking date.")
```

- The first argument is the label.
- The second is the value.
- `help=` is the tooltip text.

A real page does not type that sentence a second time. It takes it from the file, so the two can never differ.

## An owner

An **owner** is the one person who answers questions about a metric or a dashboard, and fixes it when it breaks. Give one name, not a team list. In `metrics.yml`, An owns Paid bookings and Hoa owns Average booking value.

## Retire dashboards

A dashboard that nobody uses does not go away. People still find it, believe it and have to maintain it. Check the view counts every quarter. Retire the pages that nobody opens.

## Tell readers when a definition changes

A number that moves without a reason looks like a bug. Write down three things: the date, the old rule and the new rule.

```python
with st.expander("What changed"):
    st.markdown(
        "2026-04-01. Old rule: revenue counted paid and pending bookings. "
        "New rule: paid bookings only. March 2026 was 1.35M and is now 1.20M."
    )
```

## Common mistakes

- Showing the time the job ran as if it were the age of the data.
- Typing the date or a definition into the app. It stays the same when the data or the file changes.
- Warning on every visit. Readers stop reading a warning that is always there.
- Naming no owner, or naming a whole team.
- Changing a definition and telling nobody.

Press `n` to move on.
