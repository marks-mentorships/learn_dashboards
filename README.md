# Learn dashboards and metrics

A terminal course about the last step of data work: turning a clean table into a dashboard people trust. You define a metric once, query it correctly, choose a chart, build a Streamlit app on DuckDB, test it, and keep it fresh. It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash).

The course follows a small homestay booking company. Marketing says revenue for March is 1.20M. Sales says 1.35M. Both queries are correct. You find out why, and build the page that ends the argument.

## Who it is for

Students and people early in their career who want to work as a data analyst, analytics engineer or data engineer. You should be able to:

- write SQL with joins, `GROUP BY`, `WITH` and window functions
- read and change a short Python script
- use a terminal and Git

You do not need to know Streamlit, Altair or any BI tool.

## What you'll be able to do

- Write a metric definition that two teams cannot read in two ways
- Query ratios, distinct counts and period changes without the usual mistakes
- Break a metric into a tree and find which part moved
- Choose a chart from the question, and fix one that misleads
- Build a Streamlit dashboard with filters, cached queries and a KPI row
- Write tests that notice a wrong number
- Show how fresh the data is, what each number means and who owns it
- Judge a BI tool with five questions

## What you need installed

- **Git**
- **[uv](https://docs.astral.sh/uv/)**, the tool that installs the course and Python (3.11 or newer)
- A web browser, and port **8501** free for Streamlit

No Docker, no account and no cloud service. After the installation, everything works offline.

## Start

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_dashboards.git
cd learn_dashboards
uv venv
source .venv/bin/activate
uv pip install -e .
dashboards-learn
```

On Windows, run these commands in Ubuntu (WSL), not in PowerShell.

Each time you come back:

```bash
cd ~/learn_dashboards
source .venv/bin/activate
dashboards-learn
```

The course remembers where you stopped.

## How it works

Keep two terminal tabs open. The course runs in the first. You work in the second, with the virtual environment active there too (`source .venv/bin/activate`). To use a key in the course tab, type the letter, then press **Enter**.

- **Lessons**: press `l` to open the page in your browser. Read it, then press `n`.
- **Exercises**: open the file that the course names, for example `exercises/stage1/reproduce_both.sql`. The task is at the top of the file. Edit it, save it, then press `v` in the first tab to check your work.
- **SQL files**: see the result with `python run_sql.py exercises/stage1/reproduce_both.sql`.
- **Streamlit files**: see the page with `streamlit run exercises/stage5/first_app.py`. If no browser opens, go to `http://localhost:8501`. Press **Ctrl + C** to stop the app.
- **The practice database** is built on your computer by `python data/build.py`. You do this in Stage 0. If you break it, run the command again.

| Key | Action |
| --- | --- |
| `l` | Open the lesson in your browser |
| `v` | Check your work |
| `h` | Show hints |
| `n` | Mark this item as done and go to the next one (an exercise must pass first) |
| `s` | Skip this exercise if you already know it |
| `p` | Previous item |
| `c` | Open the full curriculum in your browser |
| `x` | Reset this exercise |
| `r` | Reset your progress and go back to the start |
| `q` | Quit |

## Study with an AI tutor

If you use an AI coding agent (Claude Code, Codex, Copilot, Cursor or Gemini CLI), the course has a tutor for it. Open the agent in the course folder and type:

```
tutor me
```

- The tutor asks a few questions to see what you already know. Then it teaches with one question at a time.
- Say `I'm stuck` when an exercise does not pass. The tutor checks your file with the course's own check and helps you find the mistake. It does not hand you the solution.
- Say `resume` next time. The tutor keeps your skill map in `tutor-state.md`, a private file that git ignores.
- Say `just tell me` if you want the answer to one question anyway.

You do not need an agent for the course. Everything works without one.

## Curriculum

10 stages, 53 items: 19 lessons and 34 exercises. Each stage ends with a quiz.

| Stage | Lessons | Exercises | Topics |
| --- | --- | --- | --- |
| 0 Setup | 2 | 2 | The practice database · the grain of a table · a first Streamlit page |
| 1 One metric, one definition | 2 | 4 | Two revenues · explaining a gap · a definition card · one shared view |
| 2 Queries that stay right | 2 | 5 | Ratios · fan-out joins · distinct counts · month over month · missing days |
| 3 Metric trees | 2 | 3 | Revenue as visits × conversion × booking value · finding what moved · guardrails |
| 4 Choose the chart | 2 | 4 | Question to chart · trends · ranked bars · honest axes · color |
| 5 A Streamlit app on DuckDB | 3 | 4 | Reruns · filters · query parameters · date ranges · caching |
| 6 KPI row and layout | 1 | 3 | A KPI row · comparisons · parts that add up |
| 7 Test the numbers | 2 | 3 | Tests for a metric · reconciling with the source · testing an app |
| 8 Keep it trusted | 1 | 4 | Freshness · definitions on the page · owners · your final dashboard |
| 9 Judge a BI tool | 2 | 2 | Five questions · a fair trial with must-haves and weights |

## Where it fits

The learning path is: terminal, Git, SQL, Python, Docker, then the tool courses, then the capstone. This is one of the tool courses. Take it after the SQL and Python courses.

- Before: [learn_terminal](https://github.com/marks-mentorships/learn_terminal), [learn_git_github](https://github.com/marks-mentorships/learn_git_github), and the SQL and Python courses
- Beside it: [learn_snowflake](https://github.com/marks-mentorships/learn_snowflake) for a cloud warehouse, [learn_ai_agents](https://github.com/marks-mentorships/learn_ai_agents) for AI agents
- The story: the analytics-stack comic in learn-data, chapter 4
- After: the capstone, where you build the whole path from an app database to a dashboard. The last lesson of this course also says what to learn next.

## For contributors

`SPEC.md` is the design record: every item, its task, solution and check. `CLAUDE.md` is the authoring guide. Lessons are written in Markdown and built to HTML with `uv run python build_lessons.py`. Run the tests with `uv run pytest`.
