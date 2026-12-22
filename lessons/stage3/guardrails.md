# Input metrics, output metrics and guardrails

## Output metrics

An **output metric** shows the result. Paid revenue is one. It moves late: when revenue falls, the cause happened before.

## Input metrics

An **input metric** is something a team can change soon. Visits and conversion are input metrics. Hoa can run a campaign this week to get more visits. Nobody can change revenue directly.

## Guardrails

A **guardrail** is a metric that must not get worse while you push another one.

Say Bao's team pushes paid bookings up with an offer that people book and then cancel. Bookings go up, and so does the **cancellation rate**. That is not a win.

![A blue arrow pushes paid bookings up. Beside it, a rail marks the 8 percent limit for the cancellation rate. January 2026 at 7.8 percent and March at 7.2 percent are under the rail. February at 8.7 percent is above it and highlighted.](../../images/stage3/guardrails/01_guardrail_rail.png)

## Choose a small set

- **One output metric**: paid revenue
- **Two or three input metrics**: visits, conversion
- **One or two guardrails**: cancellation rate

A long list does not work. Nobody watches twelve numbers, and each one gets less attention.

## Denominators

A rate is one count divided by another. The **denominator** is the one you divide by.

The team defines the cancellation rate as cancelled bookings divided by **all** bookings: paid, pending and cancelled. The team's limit is 8%.

This is not the revenue rule. Revenue counts paid bookings only. Each booking has one status, so the paid count leaves out every cancelled booking. Divide by all bookings. Write the denominator in the definition.

## Worked example: March 2026

Put this in `scratch.sql`:

```sql
SELECT status, count(*) AS bookings
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status
ORDER BY status;
```

```bash
python run_sql.py scratch.sql
```

```
┌───────────┬──────────┐
│  status   │ bookings │
│  varchar  │  int64   │
├───────────┼──────────┤
│ cancelled │      248 │
│ paid      │     2779 │
│ pending   │      410 │
└───────────┴──────────┘
```

All bookings: 248 + 2,779 + 410 = 3,437.

| Denominator | Calculation | Rate | Against the 8% limit |
|---|---|---|---|
| all bookings | 248 / 3,437 | 7.2% | under |
| paid bookings only | 248 / 2,779 | 8.9% | over |

Same month, same cancellations. The wrong denominator raises a false alarm.

## Common mistakes

- Dividing by paid bookings, because revenue uses paid bookings.
- Watching a guardrail only after it breaks. Put it next to the metric you push.
- Rounding the rate before you compare it with the limit. 8.2% rounded to two decimals is 0.08, which is not above 0.08.
- Picking a guardrail that the push cannot harm. It guards nothing.

Press `n` to move on.
