# Welcome: from a table to a dashboard people trust

## The last mile

A warehouse full of clean tables helps nobody until someone can read a number from it. A **dashboard** is a page that shows those numbers. This course takes you from a table to a dashboard.

![A path leads from three rows of fct_bookings through definition, query, chart, app, test and owner to a dashboard that shows paid revenue of 1,200,000 dollars for March 2026.](../../images/stage0/welcome/01_table_to_dashboard.png)

## What makes people trust a dashboard

A number on a screen is easy to make and hard to trust. A trusted dashboard has these:

| It has | So that | You learn it in |
|---|---|---|
| One definition for each metric | Two teams get the same number | Stage 1 |
| A correct query | The number is not too high or too low | Stage 2 |
| A chart that fits the question | Readers do not see the wrong story | Stage 4 |
| A test | A wrong number is noticed | Stage 7 |
| A freshness note | Readers know how old the data is | Stage 8 |
| An owner | Readers know who to ask | Stage 8 |

A **metric** is a number that a team follows over time, such as paid revenue.

The other stages cover metric trees (Stage 3), building the app with Streamlit (Stages 5 and 6) and judging a BI tool (Stage 9). **Streamlit** is a Python library that turns a script into a web page.

## The company

The data comes from a made-up homestay booking company in Hanoi.

- **Linh**, the founder, asks questions.
- **An**, the analyst, answers them. You help An.
- **Hoa**, the marketing lead, and **Bao**, the sales lead, read the dashboards.
- **Tuan** is the engineer.

## How the course runs

Use two terminal tabs.

- **Tab 1** runs the course: `dashboards-learn`.
- **Tab 2** is where you run your own commands, from the `learn_dashboards` folder.

Both tabs need the virtual environment. In a new tab, run:

```bash
cd ~/learn_dashboards
source .venv/bin/activate
```

The keys in tab 1. Type the letter, then press **Enter**.

| Key | Action |
|---|---|
| `l` | Open the lesson in your browser |
| `h` | Show hints |
| `v` | Check your work |
| `n` | Mark this item as done and go to the next one (an exercise must pass first) |
| `s` | Skip an exercise you already know |
| `p` | Previous item |
| `c` | Open the full curriculum |
| `x` | Put the exercise file back as it was |
| `r` | Reset your progress |
| `q` | Quit |

Each exercise is one file. The task is written at the top of the file. Edit it, save it, then press `v`.

In tab 2 you use two commands:

- `python run_sql.py <file>` runs a SQL file and prints the result of its last statement.
- `streamlit run <file>` starts an app. Press **Ctrl + C** to stop it.

## Build the practice database

The data lives in **DuckDB**, a database that keeps everything in one file and needs no server.

The course does not download that file. A script, `data/build.py`, builds it on your computer. It always makes the same rows, so your numbers match the ones in the lessons. If you break the data, run the script again.

## Worked example

In tab 2, build the database:

```bash
python data/build.py
```

It prints the path of the new file. Yours starts with your own home folder:

```text
built /Users/you/learn_dashboards/data/homestay.duckdb
```

Now run the SQL file of the next exercise, before you change it:

```bash
python run_sql.py exercises/stage0/build_data.sql
```

```text
┌──────────┐
│ bookings │
│  int64   │
├──────────┤
│    38305 │
└──────────┘
```

The table has 38,305 bookings. `int64` is the type of the column: a whole number.

## Common mistakes

- **The virtual environment is not active in tab 2.** You see errors such as `command not found` or `No module named 'duckdb'`. Run `source .venv/bin/activate`.
- **Running a command from another folder.** The paths start at the `learn_dashboards` folder. Run `cd ~/learn_dashboards` first.
- **Skipping the build.** `run_sql.py` then says `data/homestay.duckdb is missing. Build it first: python data/build.py`.

Press `n` to move on.
