# Course card: Learn dashboards and metrics

From a clean table to a dashboard people trust: one metric definition, queries that stay right, the right chart, a Streamlit app on DuckDB, tests and trust signals. The learner knows SQL up to window functions and basic Python, but no Streamlit or Altair. Each exercise is one `.sql`, `.py` or `.yml` file. The SQL and app checks run on two datasets, so a typed-in number fails.

- **Command:** `dashboards-learn`, installed in the course's `.venv`. From your shell, run it as `.venv/bin/dashboards-learn`. If `.venv` is missing, the learner has not installed the course yet: send them to "Start" in `README.md`.
- **Stages and place:** `.venv/bin/dashboards-learn list` prints numbers and titles. `>>` marks the item the course is on. Its id is the first line of `progress.txt` after the warning (no file yet: the first item).
- **Files of an item:** exercise `exercises/stageN/<id>.sql`, `.py` or `.yml`, with the task in the comment at the top. Hints `hints/stageN/<id>.md`. Lesson pages `lessons/stageN/*.md` (not the `.html`).
- **Check:** `.venv/bin/dashboards-learn verify`. It checks only the item the course is on. It exits with 0 on a fail too: read the `PASS` and `FAIL` lines. A pass is saved in the learner's progress. It can take 15 seconds or more, and it needs no running app.
- **See the rows of a query:** `.venv/bin/python run_sql.py exercises/stageN/<id>.sql`. The learner types `python run_sql.py exercises/stageN/<id>.sql` in their second terminal tab. It opens the database for writing: when the file has `CREATE VIEW`, leave the run to the learner.
- **Pages are visual:** a `.py` exercise that says `streamlit run` at the top draws a page in the browser (most of Stages 4, 5, 6 and 8). Stage 4 is about the chart and Stage 6 about the layout. You cannot see the page, and the check does not judge how it looks. Do not start Streamlit yourself. Ask the learner to run `streamlit run exercises/stageN/<id>.py` and to describe the page: the title, the kind of chart, what the axes say, which number stands out. Then ask what a reader would conclude from it.
- **Must be running:** nothing. `data/homestay.duckdb` must exist: the learner builds it in item 2 with `python data/build.py`, and again if it breaks.
- **Move to another item:** the learner types `dashboards-learn --go <number from list>` in the course tab. Do not run it yourself: it opens the course screen. A jump is safe once the database is built: no exercise needs an earlier one.
- **Skill map:** the 10 stages from `list`, one line each.
- **Closed, never open:** `tests/` (the checks, the solutions and the wrong answers), `SPEC.md`, `curriculum.yaml`, `data/build.py` (it plants the problems that the learner must find; the learner may run it), and the `answer` and `explanation` lines in `quiz/`.
- **Your eyes only, never show or reword:** `hints/` (Hint 3 is nearly the answer) and the quiz prompts. Read prompts only with `grep "prompt:" quiz/stageN.yaml`, and change the numbers when you use one.
- **Open:** `README.md`, `GLOSSARY.md`, `lessons/`, `exercises/`, `originals/` (the untouched exercise files), `apps/`, `metrics/`, `run_sql.py`.
