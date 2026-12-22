# Run a fair trial

The team has four tools to try. Their names are made up: Lotus, Bamboo, Pebble and Harbor. A **trial** is a short test of each tool before you pay for one. It is fair when every tool gets the same task and the same rules.

![A score table for four tools sorted by total: Harbor 22, Pebble 18, Lotus 17, Bamboo 16. The Pebble row is crossed out because it scored 0 on the modeling layer, a must-have.](../../images/stage9/fair_trial/01_score_table.png)

## Write the weights before the demos

A **weight** says how much one question counts. The team agrees on the weights first. If you choose them after the demos, you can move them until your favorite wins.

The weights are in the table `tool_weights`:

```sql
SELECT question, weight FROM tool_weights;
```

```text
┌─────────────────────────┬────────┐
│        question         │ weight │
│         varchar         │ int64  │
├─────────────────────────┼────────┤
│ speaks_sql              │      2 │
│ data_stays_in_warehouse │      1 │
│ team_can_run_it         │      2 │
│ modeling_layer          │      2 │
│ fits_elt                │      1 │
└─────────────────────────┴────────┘
```

## Must-haves are not weights

A **must-have** is a condition a tool has to meet. A tool that fails one is out, whatever its total.

`modeling_layer` is this team's must-have. Its weight is 2, the same as two other questions. The weight alone does not make it the most important one. The must-have rule does: a high score elsewhere cannot make up for a 0 here.

In the picture, Pebble has the second-best total. It is still out.

## Same task for all

Give each tool the same job: rebuild the Stage 8 page, with:

- The paid revenue definition.
- A city filter.
- A freshness note.

If each vendor shows its own demo, you compare demos, not tools.

## Ask two readers

Builders judge how easy it is to build. Readers judge whether they can find and trust a number. Ask two people who will only read, such as Hoa and Bao, not only the builders.

## Count the cost of leaving

One day you may change tools. Can you export the definitions and the queries as text? If not, you have to write them all again.

## Worked example

Work out Bamboo's **weighted score** by hand: multiply each score by the question's weight, then add the results. Each score goes from 0 to 3.

```sql
SELECT question, score FROM tool_scores WHERE tool = 'Bamboo';
```

```text
┌─────────────────────────┬───────┐
│        question         │ score │
│         varchar         │ int64 │
├─────────────────────────┼───────┤
│ speaks_sql              │     2 │
│ data_stays_in_warehouse │     1 │
│ team_can_run_it         │     3 │
│ modeling_layer          │     2 │
│ fits_elt                │     1 │
└─────────────────────────┴───────┘
```

| Question | Score | Weight | Score times weight |
|---|---|---|---|
| `speaks_sql` | 2 | 2 | 4 |
| `data_stays_in_warehouse` | 1 | 1 | 1 |
| `team_can_run_it` | 3 | 2 | 6 |
| `modeling_layer` | 2 | 2 | 4 |
| `fits_elt` | 1 | 1 | 1 |
| **Total** | | | **16** |

Bamboo scored more than 0 on `modeling_layer`, so it stays in. The exercise does the same for all four tools with one query. Run your file from the course folder, then press `v` to check it:

```bash
python run_sql.py exercises/stage9/score_tools.sql
```

## Where to go next

The capstone course is the next step. There you build the whole path from the app database to a dashboard.

## After this course

The next exercise is the last one. After it, learn these next:

- The **capstone** course: you build the whole path from an app database to a dashboard.
- A cloud warehouse: [learn_snowflake](https://github.com/marks-mentorships/learn_snowflake).
- AI agents that query your data: [learn_ai_agents](https://github.com/marks-mentorships/learn_ai_agents).

Then build one dashboard on data you care about. Write its definitions first.

## Common mistakes

- Setting the weights after the demos.
- Treating a must-have as a large weight. A large total can still hide a 0.
- Dropping only the failed row instead of the whole tool.
- Letting only builders try the tools.
- Forgetting to ask how you would leave.

Press `n` to move on.
