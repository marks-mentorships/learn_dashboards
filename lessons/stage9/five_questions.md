# Five questions for any BI tool

Linh asks: should we buy a tool, or keep our own app? A demo always looks good. Judge a tool by how it fits your team, not by its demo.

A **BI (business intelligence) tool** is a product that lets people read, filter and share data without writing an app. Hoa opens it and builds her own chart. Nobody writes Python for her.

![A clipboard with five ticked boxes is held next to a screen labelled "any BI tool": speaks SQL, data queried in place, our team can run it, modeling layer (highlighted), built for ELT.](../../images/stage9/five_questions/01_checklist.png)

## The five questions

A **warehouse** is the database that holds the company's data for analysis. In this course the DuckDB file plays that part.

| Name | Question | What to watch for |
|---|---|---|
| `speaks_sql` | Does it speak SQL to our warehouse? | Can you read the query behind a chart, and run it yourself? |
| `data_stays_in_warehouse` | Where does the data live? | Queried in place, or copied into the tool? A copy is called an **extract**, and it can be old. |
| `team_can_run_it` | Who does the work? | Analysts, engineers or everyone? Do you have those people? |
| `modeling_layer` | Does it have a modeling layer? | A **modeling layer** is the part of a tool where a metric is defined once, for every chart to use. It is also called a semantic layer. |
| `fits_elt` | Was it built for ETL or ELT? | See below. |

The names in the first column are used in the exercises.

**ETL** means extract, transform, load: clean the data first, then load small, finished files. **ELT** means extract, load, transform: load everything, then clean it inside the warehouse with SQL. A tool built for ETL expects small, clean extracts. A team that works the ELT way has large tables in the warehouse and wants the tool to query them there.

## Why the fourth question matters most

Without a modeling layer, each person writes the definition again in each chart. Hoa counts paid bookings only. Bao counts pending ones too. You are back to two numbers called Revenue.

This matters so much that the team treats it as a **must-have**: a tool without it is out. The next lesson shows how that works.

## When a Streamlit app is enough

A Streamlit app is often enough when you have:

- A few pages.
- A team that writes Python.
- An unusual interaction that a ready-made tool does not offer.

It is often not enough when you have:

- Many readers who want to build their own charts.
- **Row-level permissions**: each reader may see only some rows. In Streamlit you have to build this yourself.
- Scheduled emails. You have to build this yourself too.

## Worked example

Here are the five questions, answered for the app from Stage 8:

| Question | Answer for our app |
|---|---|
| Speaks SQL? | Yes. Every number comes from a SQL query that you can read. |
| Where does the data live? | In the DuckDB file. The app queries it and keeps each result for up to 10 minutes (`ttl=600`). |
| Who does the work? | Someone who writes Python. Hoa cannot add a chart alone. |
| Modeling layer? | None of its own. The course used `metrics.yml` for the definition text and one shared SQL string, `PAID`, for the filter. |
| ETL or ELT? | Fits ELT: the tables are already in the database, and the app queries them there. |

The app passes some questions and not others. That is normal. Which answers are good enough depends on the team.

## Common mistakes

- Choosing from the demo. The demo uses clean data and a person who knows the tool well.
- Asking only "can it draw this chart?". Almost every tool can.
- Forgetting the people. A tool that only one engineer can change stops when she is away.
- Thinking a shared title means a shared definition. Two charts called Revenue can count different rows.

The next exercise is a file of complaints. Name the question that would have caught each one, using the names in the first column. Press `v` to check your answers.

Press `n` to move on.
