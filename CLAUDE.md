# learn_dashboards: authoring guide

A terminal course about metrics and dashboards (`dashboards-learn`). It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners know SQL up to window functions, basic Python, the terminal and Git. Do not teach those again. They do not know Streamlit or Altair.

`SPEC.md` is the design record. Read the parts "Versions", "Dataset" and "Verifier" and your own stage before you write anything. Its code has been run: copy it, do not retype it. The script at the top of `SPEC.md` extracts every code block into place.

The engine (menu, progress, quiz, `LocalVerifier`) is the shared `learn_engine` package. This repo holds only content, `data/`, `verifier/dashboard.py` and `verifier/checks.py`.

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` (lessons only; an exercise points at the lesson it practises) |
| Exercise | `exercises/stageN/<id>.sql`, `.py` or `.yml`. The task is the comment at the top. |
| Original | `originals/stageN/<same name>`: an identical copy, used by the `x` key |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections. Hint 3 is nearly the answer. |
| Check | `tests/stageN/test_<id>.py` |
| Reference solution | `tests/solutions/stageN/<same name>` |
| Wrong answer | `tests/wrong/stageN/<same name>`: a plausible mistake that must fail (optional) |
| Quiz | `quiz/stageN.yaml`, attached to the stage's last item |
| Drawings | `drawings/src/stageN/<lesson id>/NN_name.js`, rendered to `images/stageN/<lesson id>/NN_name.png` |

After writing Markdown, build the HTML: `uv run python build_lessons.py lessons/stageN/<id>.md`. Never edit `.html` by hand.

## Writing style

- Short, plain sentences. Active voice. One idea per sentence. Bold a term the first time you define it.
- Show the code, then say what each part does in a short list.
- Show real output. Run the command and paste what it prints. Learners compare it with their own screen.
- The people are Linh (founder), An (analyst), Hoa (marketing lead), Bao (sales lead) and Tuan (engineer). The learner helps An.
- Use the numbers in the "Key numbers" table of `SPEC.md`. March 2026 is 1.20M paid and 1.35M with pending, always.
- No filler words, no hype and no em dashes in lesson text. The `Stage N — Title` form in `curriculum.yaml` is the one exception.
- Name no real BI product as better or worse than another. The tools in Stage 9 are made up.

**Lesson page:** `# Title`, short sections with `##` headings, at least one drawing next to the text it explains, the worked example, a `## Common mistakes` list, and the last line `Press \`n\` to move on.` Do not show the solution of the exercise that follows. Use another metric, month or city.

**Exercise file:** the comment says what is wrong or missing, the exact output (column names, labels, widget keys, number format) and how to run it. Everything the check looks for must be written there. Mark each gap with `TODO`.

## The tools

- **Versions are pinned.** See `SPEC.md`. The checks read parts of Streamlit that are not a public API, so an upgrade means running every solution again.
- **SQL dialect: DuckDB 2.0.** Write `AS` before every alias. `created_at day` is a syntax error because `day` is a keyword. `date_trunc` on a date returns a timestamp.
- **Run SQL** with `python run_sql.py <file>`. Do not tell learners to install the DuckDB command line.
- **Apps** are run with `streamlit run <file>` from the repo root. Every app reads its database path from `HOMESTAY_DB` with `data/homestay.duckdb` as the default, opens it with `read_only=True` inside `with`, and passes values as `?` parameters.
- **Charts** use Altair through `st.altair_chart`, never `st.line_chart` or `st.bar_chart`: those produce layered specifications that the checks do not read.
- **Dates** never come from the clock. The data ends on 2026-03-31, and `HOMESTAY_TODAY` defaults to 2026-04-01.
- Each exercise stands alone. Learners can skip with `s`, so never depend on a file they wrote earlier. Give the finished earlier parts in the scaffold.

## Checks

Every exercise has `verifier: dashboard`. `DashboardVerifier` checks the syntax for the file type, then runs the file named in `test:` with pytest. Use the helpers in `verifier/checks.py`.

- Run every SQL and app check on both datasets: `@pytest.mark.parametrize("kind", KINDS)`. The second one has other numbers, so a typed-in answer fails. Only written answers (`.yml`) are checked on the course data alone.
- Check the result, not the wording of the code. Learners may get there another way. The one exception is `ttl` in `cache_queries`, which cannot be seen from outside.
- Never measure time. Count calls instead, as `cache_queries` does.
- The untouched scaffold must fail. So must the common wrong answer.
- Fail with `pytest.fail("One sentence that says what to fix.")`. Learners see the first 200 characters.
- Do not call `pytest.fail` inside an `except` block, and do not put spaces in `parametrize` ids. The engine's parser loses the message in both cases.
- Never open `data/homestay.duckdb` in a check. The learner's running app may hold it. Use `db()`, `run_sql()` and `run_app()`. Only `build_data` looks at the real file.

## Quizzes

8 questions for each stage, one for each quiz topic in `SPEC.md`. `multiple_choice` with options `a` to `d`, or True/False, with an `explanation` and a `related_item` that names an item id from the stage. Copy the format of `learn_git_github/quiz/stage1.yaml`. Keep the options similar in length: the right one must not be the longest. Spread the right answers over a, b, c and d.

## Drawings

Load the `draw-like-me` skill and follow its style. Copy the pipeline (`drawings/render.py`, `drawings/helpers.js`, `drawings/package.json`, `drawings/package-lock.json`) from `learn_git_github`.

- One drawing for each lesson, the one described under **Diagram** in `SPEC.md`. Add another only when the text needs it.
- The first line is `// size: 2000x900` (800 to 1200 high). The second is a comment that says what the reader should understand. End with `signature();`.
- Draw real data: the table rows, numbers and column names from the practice database.
- One or two violet highlights and at most one blue accent.
- Render with `uv run python drawings/render.py <file>`, then open the PNG. Fix cut or overlapping text and wrong data, and render again until it is clean.
- Link it as `![alt text that describes the picture](../../images/stageN/<id>/NN_name.png)`.

## Tests

```bash
python data/build.py                     # once, or after changing data/build.py
uv run pytest                            # tests/engine: solutions, scaffolds, course files
uv run pytest tests/stage2/test_missing_days.py    # one check, on the current exercise file
```

- `tests/engine/test_solutions.py`: scaffold fails, wrong answer fails, solution passes, for every exercise.
- `tests/engine/test_course_files.py`: pages exist and are built, 3 hints, originals equal exercises, drawings resolve and have alt text, quizzes have 8 questions and varied answers.

If you change `data/build.py`, every number in `SPEC.md` and in the lessons changes. Avoid it. If you must, update them all.

## Rules for agents working in parallel

- Touch only your own stage's files. Do not edit `curriculum.yaml` ids or order, `data/`, `metrics/`, `apps/`, `verifier/` or `run_sql.py`. If one of them blocks you, say so in your report.
- Do not commit, push or open pull requests unless your task says so.
- Stop every Streamlit server you start.
