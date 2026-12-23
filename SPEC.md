# SPEC: Learn dashboards and metrics

The design record of this course. Builders work from it, and it stays in the repo. `curriculum.yaml` holds the order of the items; this file says what each one teaches, gives, asks and checks. If the two disagree, fix both in the same commit.

**The course in one paragraph.** A learner starts with modeled tables and ends with a dashboard people can trust. On the way they settle the argument from the analytics-stack comic (marketing says revenue is 1.20M, sales says 1.35M), write metric queries that stay right, walk a metric tree, choose charts, build Streamlit apps on DuckDB, test them, and keep them trusted. 10 stages, 53 items: 19 lessons and 34 exercises.

**What the learner needs first.** SQL up to window functions, basic Python, the terminal and Git. Altair and Streamlit are taught here.

## How to read and use this file

- Each item is a `###` heading: id, type, title. Items are in curriculum order.
- The comment block at the top of a `scaffold` **is** the task statement as the learner reads it. The CLI tells learners to open the exercise file for instructions, so there is no separate exercise page.
- Code blocks carry a second word that says what they are, so a script can extract them:

| Block | Goes to |
|---|---|
| `scaffold` | `exercises/stageN/<id>.<ext>` and an identical copy in `originals/stageN/` |
| `solution` | `tests/solutions/stageN/<id>.<ext>` |
| `wrong` | `tests/wrong/stageN/<id>.<ext>`: a plausible wrong answer that must fail |
| `test` | `tests/stageN/test_<id>.py` |
| `file=<path>` | that path in the repo |

This writes all of them. Run it once, from the repo root, before the stage builders start:

```python extract
import re
import shutil
from pathlib import Path

item = None
for part in re.split(r"(?m)^(?=### |## )", Path("SPEC.md").read_text()):
    found = re.search(r"\*\*File\.\*\* `exercises/(stage\d+)/(\w+)(\.\w+)`", part)
    for tag, body in re.findall(r"^```\w+ (\S+)\n(.*?)^```$", part, re.S | re.M):
        if tag.startswith("file="):
            targets = [tag[5:]]
        elif found and tag in ("scaffold", "solution", "wrong", "test"):
            stage, name, ext = found.groups()
            targets = {
                "scaffold": [f"exercises/{stage}/{name}{ext}", f"originals/{stage}/{name}{ext}"],
                "solution": [f"tests/solutions/{stage}/{name}{ext}"],
                "wrong": [f"tests/wrong/{stage}/{name}{ext}"],
                "test": [f"tests/{stage}/test_{name}.py"],
            }[tag]
        else:
            continue
        for target in targets:
            Path(target).parent.mkdir(parents=True, exist_ok=True)
            Path(target).write_text(body)
```

- **Hints** are given inline as 1, 2, 3. In `hints/stageN/<id>.md` they become `## Hint 1`, `## Hint 2` and `## Hint 3`. Put the code of hint 3 in a code block.
- Every scaffold, solution and wrong answer in this file was run against its test with the pinned versions, on Python 3.11, 3.13 and 3.15: scaffolds and wrong answers fail, solutions pass. If you change one, run all three again.
- Numbers quoted in lesson outlines come from the generated database. Copy real output into lessons; do not type it from memory.

## Versions

Installed and tested together on 2026-12-22, macOS arm64:

| Package | Pin | Note |
|---|---|---|
| Python | `>=3.11` | `uv venv` without a version picked 3.14 here |
| streamlit | `==1.69.0` | includes `streamlit.testing.v1.AppTest` |
| duckdb | `==2.0.1` | |
| pandas | `==3.1.2` | Streamlit 1.69 accepts pandas below 4 |
| altair | `==6.4.0` | Streamlit 1.69 accepts altair below 7 |
| pyyaml, pytest | `>=6.0`, `>=8.0` | 6.0.5 and 9.2.0 tested |
| learn-engine | git tag `v0.1.2` | |

Pin the first four exactly in `pyproject.toml`: the checks read Streamlit's chart messages and metric colors, which are not a public API. pyarrow arrives with Streamlit (26.0.1 tested).

Behaviour of these versions that shapes the content. All of it was observed, not assumed:

- **DuckDB 2.0**: `/` is always float division. `1/0` is `inf` and `0/0` is `nan`, not an error. `date_trunc('month', <date>)` returns a `TIMESTAMP`. An alias that is a keyword needs `AS`: `created_at AS day` works and `created_at day` is a syntax error. `avg(<boolean>)` is an error; cast to `INT`. The sum of integers is a `HUGEINT`, which becomes `float64` in pandas, so an empty sum is `nan` in a DataFrame and `None` from `fetchone()`.
- **DuckDB files**: several processes may read, or one may write. The error is `IO Error: Could not set lock on file`. In one process, opening the same file read-only and read-write at once is also an error.
- **DuckDB cursors**: `con.sql()` after an unread `con.execute(...)` result raises `ResourceInUseException`. The course uses one short connection per query, so learners do not meet it.
- **AppTest**: an exception in the app lands in `at.exception` and does not raise. Caches are shared by all AppTest runs in one process. Charts come from `at.get("vega_lite_chart")` with the specification in `.proto.spec`.
- **Altair**: by default the order of rows does not sort a bar chart. `sort="-x"` does, and `sort=None` keeps the row order.
- **Streamlit first run**: it asks for an email address in the terminal. `.streamlit/config.toml` below turns that off, and usage statistics too.

## Prerequisites (`requires:`)

`curriculum.yaml` has a top-level `requires:` block: Python 3.11 or newer, `uv`, port 8501 free. No Docker, no account, no network after installation. `dashboards-learn doctor` checks it.

## Dataset

A made-up homestay booking company in Hanoi, the one from the analytics-stack comic. `data/build.py` writes `data/homestay.duckdb` (about 1 MB, under a second). The file is not committed. The people: Linh (founder), An (analyst), Hoa (marketing lead), Bao (sales lead), Tuan (engineer).

| Table | One row is | Rows | Columns |
|---|---|---|---|
| `dim_listings` | a homestay | 120 | `listing_id`, `listing_name`, `city`, `price_per_night` |
| `fct_bookings` | a booking | 38,305 | `booking_id`, `user_id`, `listing_id`, `created_at` DATE, `channel`, `status`, `nights`, `amount` |
| `fct_visits` | a channel on a day | 1,820 | `visit_date` DATE, `channel`, `visits` |
| `dash_daily_revenue` | a day, as the dashboard saved it | 89 | `day` DATE, `revenue` |
| `dashboard_catalog` | a dashboard | 10 | `dashboard_id`, `title`, `owner`, `views_90d` |
| `tool_scores` | a tool and a question | 20 | `tool`, `question`, `score` |
| `tool_weights` | a question | 5 | `question`, `weight` |

Dates run from 2025-01-01 to 2026-03-31. Ids, nights and amounts are BIGINT; names are VARCHAR. Amounts are whole US dollars. `status` is `paid`, `pending` or `cancelled`. `channel` is `direct`, `search`, `social` or `partner`. Cities: Hanoi, Da Nang, Ho Chi Minh City, Hoi An, Da Lat, Hue.

`amount` equals `nights * price_per_night` until February 2026. March amounts are scaled so the totals land on the comic's numbers. Do not write an exercise that relies on that product.

**Planted on purpose**

| What | Where | Used by |
|---|---|---|
| Paid 1,200,000 and pending 150,000 | March 2026 | Stage 1 |
| Social visits stop converting | February 2026 | `find_the_branch` |
| Partner has 0 visits and 0 bookings | every Monday | `conversion_rate` |
| Days without a paid booking | Hue, 29 of the 90 days of Q1 2026 | `missing_days`, `date_filter` |
| Doubled, missing and pending-included days | `dash_daily_revenue`: 01-20, 02-14, 03-09 | `reconcile_to_source` |
| A dashboard with no owner and no views | id 1 | `audit_dashboards` |
| The second-best tool fails the must-have | Pebble | `score_tools` |

**Key numbers** (paid bookings only, except the last column)

| Month | Bookings | Revenue | Guests | Visits | Conversion | Avg booking value | Cancelled share of all bookings |
|---|---|---|---|---|---|---|---|
| 2025-03 | 1,858 | 847,760 | 1,438 | 40,385 | 0.0460 | 456.28 | 0.0820 |
| 2025-12 | 2,761 | 1,232,800 | 1,955 | 59,614 | 0.0463 | 446.50 | 0.0797 |
| 2026-01 | 2,947 | 1,333,160 | 2,064 | 63,779 | 0.0462 | 452.38 | 0.0776 |
| 2026-02 | 2,268 | 1,020,600 | 1,667 | 59,164 | 0.0383 | 450.00 | 0.0875 |
| 2026-03 | 2,779 | 1,200,000 | 1,989 | 66,906 | 0.0415 | 431.81 | 0.0722 |

**The second dataset.** The checker also builds a copy with seed 5 and March totals of 900,000 and 90,000. SQL and app checks run on both, so a typed-in number cannot pass. Learners never see that file, only the sentence "On a second dataset with other numbers".

**Reproducible.** The generator uses only `random.Random(seed).random()`, whose stream is the same on every Python version, and no DuckDB or numpy randomness. The counts and totals above came out the same on 3.11, 3.13 and 3.15.

```python file=data/build.py
"""Build data/homestay.duckdb, the practice database. Same seed, same rows, on every machine."""

import math
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "homestay.duckdb"
START, END = date(2025, 1, 1), date(2026, 3, 31)
CITIES = [("Hanoi", 39), ("Da Nang", 30), ("Ho Chi Minh City", 26), ("Hoi An", 14), ("Da Lat", 9), ("Hue", 2)]
# channel: (visits per day at the start, bookings per visit)
CHANNELS = {"direct": (150, 0.080), "search": (420, 0.050), "social": (380, 0.036), "partner": (60, 0.090)}


def build(path=DB_PATH, seed=20260331, march_paid=1_200_000, march_pending=150_000):
    rnd = random.Random(seed).random  # only random(): its stream is stable across Python versions

    def pick(n):
        return int(rnd() * n)

    listings = []
    for city, count in CITIES:
        for n in range(1, count + 1):
            listings.append((len(listings) + 1, f"{city} homestay {n}", city, 70 + 10 * pick(17)))

    visits, bookings = [], []
    for d in range((END - START).days + 1):
        day = START + timedelta(days=d)
        growth = 1 + d / 454
        weekend = 1.25 if day.weekday() >= 4 else 1.0
        for channel, (base, rate) in CHANNELS.items():
            n_visits = round(base * growth * weekend * (0.9 + 0.2 * rnd()))
            if channel == "partner" and day.weekday() == 0:
                n_visits = 0  # partner sites send no traffic on Mondays
            visits.append((day, channel, n_visits))
            if channel == "social" and (day.year, day.month) == (2026, 2):
                rate = rate * 0.4  # the planted problem: social visits stop converting in February
            for _ in range(math.floor(n_visits * rate + rnd())):
                listing = listings[pick(len(listings))]
                nights = 1 + pick(5)
                r = rnd()
                pending_share = 0.12 if (day.year, day.month) == (2026, 3) else 0.02
                status = "cancelled" if r < 0.08 else "pending" if r < 0.08 + pending_share else "paid"
                bookings.append([len(bookings) + 1, 1 + int(6000 * rnd() ** 2), listing[0], day, channel,
                                 status, nights, nights * listing[3]])

    # Make March 2026 land exactly on the two totals of the story.
    for status, target in (("paid", march_paid), ("pending", march_pending)):
        rows = [b for b in bookings if b[5] == status and b[3] >= date(2026, 3, 1)]
        scale = target / sum(b[7] for b in rows)
        for b in rows:
            b[7] = round(b[7] * scale)
        diff = target - sum(b[7] for b in rows)
        for b in rows[: abs(diff)]:
            b[7] += 1 if diff > 0 else -1

    # A saved extract of the dashboard's daily numbers for Q1 2026, with three planted errors.
    daily, day_paid, day_all = [], {}, {}
    for b in bookings:
        if b[3] >= date(2026, 1, 1):
            day_paid[b[3]] = day_paid.get(b[3], 0) + b[7] * (b[5] == "paid")
            day_all[b[3]] = day_all.get(b[3], 0) + b[7] * (b[5] != "cancelled")
    for day in sorted(day_paid):
        if day == date(2026, 2, 14):
            continue  # the load for this day never ran
        value = {date(2026, 1, 20): 2 * day_paid[day], date(2026, 3, 9): day_all[day]}.get(day, day_paid[day])
        daily.append((day, value))

    shift = seed % 5  # moves the owners and view counts, so the second dataset has other answers
    titles = ["Bookings by hour", "City ranking", "Weekly bookings", "Marketing channels", "Nights per stay",
              "Host payouts", "Guest growth", "Weekend demand", "Cancellations", "Partner report"]
    owners = ["an", None, "hoa", "bao", None]
    views = [240, 0, 85, 12, 3]
    catalog = [(n + 1, t, owners[(n + shift) % 5], views[(n + shift + n // 5) % 5]) for n, t in enumerate(titles)]

    questions = ["speaks_sql", "data_stays_in_warehouse", "team_can_run_it", "modeling_layer", "fits_elt"]
    scores = {"Lotus": [3, 3, 2, 3, 3], "Bamboo": [2, 1, 3, 2, 1], "Pebble": [3, 3, 3, 0, 3], "Harbor": [1, 3, 2, 3, 2]}
    if shift:
        scores["Harbor"], scores["Lotus"] = scores["Lotus"], scores["Harbor"]
    tool_scores = [(tool, q, s) for tool, row in scores.items() for q, s in zip(questions, row)]

    frames = {
        "dim_listings": pd.DataFrame(listings, columns=["listing_id", "listing_name", "city", "price_per_night"]),
        "fct_bookings": pd.DataFrame(bookings, columns=["booking_id", "user_id", "listing_id", "created_at",
                                                        "channel", "status", "nights", "amount"]),
        "fct_visits": pd.DataFrame(visits, columns=["visit_date", "channel", "visits"]),
        "dash_daily_revenue": pd.DataFrame(daily, columns=["day", "revenue"]),
        "dashboard_catalog": pd.DataFrame(catalog, columns=["dashboard_id", "title", "owner", "views_90d"]),
        "tool_scores": pd.DataFrame(tool_scores, columns=["tool", "question", "score"]),
        "tool_weights": pd.DataFrame(list(zip(questions, [2, 1, 2, 2, 1])), columns=["question", "weight"]),
    }
    path = Path(path)
    path.unlink(missing_ok=True)
    con = duckdb.connect(str(path))
    for name, frame in frames.items():
        con.register("frame", frame)
        con.execute(f"CREATE TABLE {name} AS SELECT * FROM frame")
        con.unregister("frame")
    con.execute("ALTER TABLE fct_bookings ALTER created_at TYPE DATE")
    con.execute("ALTER TABLE fct_visits ALTER visit_date TYPE DATE")
    con.execute("ALTER TABLE dash_daily_revenue ALTER day TYPE DATE")
    con.close()
    return path


if __name__ == "__main__":
    print(f"built {build()}")
```

## Shared files

`run_sql.py` is how learners run SQL. It opens the database for writing, because `define_once` creates a view.

```python file=run_sql.py
"""Run a .sql file against the practice database and print the result of its last statement.

Usage: python run_sql.py exercises/stage1/reproduce_both.sql
"""

import sys
from pathlib import Path

import duckdb

DB = Path(__file__).resolve().parent / "data" / "homestay.duckdb"

if len(sys.argv) != 2:
    sys.exit("Usage: python run_sql.py <file.sql>")
if not DB.exists():
    sys.exit("data/homestay.duckdb is missing. Build it first: python data/build.py")
try:
    with duckdb.connect(str(DB)) as con:
        result = con.sql(Path(sys.argv[1]).read_text())
        if result is None or result.columns == ["Count"]:  # what DuckDB returns for CREATE VIEW
            print("Done. The last statement was not a SELECT.")
        else:
            result.show(max_rows=100)
except (duckdb.Error, OSError) as error:
    sys.exit(str(error))
```
```toml file=.streamlit/config.toml
[server]
showEmailPrompt = false

[browser]
gatherUsageStats = false
```
```yaml file=metrics/metrics.yml
metrics:
  - label: Paid revenue
    description: Sum of amount for bookings with status paid, by booking date. Pending and cancelled bookings are left out.
    owner: An
    unit: USD
  - label: Paid bookings
    description: Number of bookings with status paid, by booking date.
    owner: An
    unit: bookings
  - label: Average booking value
    description: Paid revenue divided by paid bookings for the same period.
    owner: Hoa
    unit: USD per booking
```
```python file=apps/revenue_app.py
"""The app under test in Stage 7. It is correct: do not change it."""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid revenue, March 2026")
cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
row = query(
    """
    SELECT count(*) AS bookings, coalesce(sum(amount), 0) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
    """,
    [city, city],
).iloc[0]
st.metric("Paid revenue", f"${row['revenue']:,.0f}")
st.metric("Paid bookings", f"{row['bookings']:,.0f}")
```

`.gitignore` must contain `.venv/`, `__pycache__/`, `*.egg-info/`, `.pytest_cache/`, `node_modules`, `data/*.duckdb`, `data/*.duckdb.wal`, `scratch.sql`, `progress.txt`, `curriculum.html` and `certificate.html`.

## Verifier

Every exercise uses `verifier: dashboard` and names a pytest file in `test:`. There is one verifier class.

**`DashboardVerifier`** (`verifier/dashboard.py`) extends the engine's `LocalVerifier`. For `.py` files it is the same: `ast.parse`, then pytest. For `.sql` files the syntax step is `duckdb.extract_statements`, and for `.yml` files `yaml.safe_load`, because `LocalVerifier` parses everything as Python. It uses the public functions of `learn_engine.verifiers.local` (engine v0.1.1).

```python file=verifier/dashboard.py
"""DashboardVerifier: a syntax check that fits the file type, then the item's pytest file.

The engine's LocalVerifier parses every exercise as Python. This course also has .sql and
.yml exercises, so only the syntax step differs. Everything else is the engine's.
"""

from pathlib import Path

import duckdb
import yaml
from learn_engine import LocalVerifier, TestResult, VerifyResult, find_item_spec
from learn_engine.verifiers.local import collection_error, parse_pytest_output, run_pytest


def _syntax_error(path: Path) -> str:
    """Return a one-line error, or an empty string when the file parses."""
    try:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".sql":
            if not duckdb.extract_statements(text):
                return "The file has no SQL statement yet."
        else:
            yaml.safe_load(text)
    except (duckdb.Error, yaml.YAMLError, OSError, UnicodeDecodeError) as error:
        return " ".join(str(error).split())[:300]
    return ""


class DashboardVerifier(LocalVerifier):
    def verify(self, exercise_path: str) -> VerifyResult:
        if exercise_path.endswith(".py"):
            return super().verify(exercise_path)
        error = _syntax_error(Path(exercise_path))
        if error:
            return VerifyResult(exercise_path, False, error)
        test = (find_item_spec(self.root, exercise_path) or {}).get("test")
        if not test:
            return VerifyResult(exercise_path, True, "No test file found for this exercise in curriculum.yaml")
        output, code = run_pytest(self.root, test, timeout=self.timeout)
        tests, extra = parse_pytest_output(output)
        if not tests or (code != 0 and all(t.passed for t in tests)):  # pytest died before or between tests
            tests.append(TestResult("tests", False, collection_error(output) or f"pytest stopped with exit code {code}"))
        return VerifyResult(exercise_path, True, tests=tests, extra=extra)
```

**`verifier/checks.py`** holds the helpers the tests share. It is not a verifier.

- `check_sql` runs the learner's file and a reference query on a private copy of the data and compares the results. Column names must match, in any order and any case. Row order counts only with `ordered=True`. Numbers may differ by `tol`, so rounding is fine. Text, dates and booleans must be equal, and `NULL` equals only `NULL`.
- `run_app` runs a Streamlit file with AppTest, with `HOMESTAY_DB` pointing at the private copy and empty caches. It fails if the app raises.
- `check_metric` compares the number on screen within 0.5%, so `$1.20M` and `$1,200,000` both pass.
- `charts`, `mark`, `zero_based` and `has_text` read the Vega-Lite specification that Streamlit sends to the browser.

Rules for tests that the engine's output parser imposes:

- Fail with `pytest.fail("one sentence that says what to fix")`. The learner sees only the first error line, cut to 200 characters.
- Never call `pytest.fail` inside an `except` block. The chained traceback puts the original error first and hides your sentence.
- No spaces in `parametrize` ids. The parser cuts the name at the first space and loses the message.
- Import `run_app`, `db` and the others from `verifier.checks`. Never open `data/homestay.duckdb`, which may be locked by the learner's running app (only `build_data` reads it).

```python file=verifier/checks.py
"""Shared helpers for the exercise tests in tests/stageN/. Every failure is one sentence that says what to fix."""

import functools
import json
import math
import os
import re
import tempfile
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import duckdb
import pyarrow as pa
import pytest
import yaml

from data.build import build

ROOT = Path(os.environ.get("COURSE_ROOT", Path(__file__).parent.parent))
KINDS = ["course", "second"]  # every check runs on both, so a typed-in number cannot pass
_TMP = tempfile.TemporaryDirectory(prefix="homestay_")


@functools.cache
def db(kind="course") -> str:
    """Build a private copy of the data. The learner's own file may be missing or locked by a running app."""
    path = Path(_TMP.name) / f"{kind}.duckdb"
    options = {} if kind == "course" else {"seed": 5, "march_paid": 900_000, "march_pending": 90_000}
    return str(build(path, **options))


def _where(kind):
    return "" if kind == "course" else "On a second dataset with other numbers: "


def _plain(value):
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, datetime) and value.time() == datetime.min.time():
        return value.date()
    return value


# --- SQL ---

def run_sql(sql, kind="course", then=None):
    """Run a script, then optionally a second query. Return (lowercase column names, rows)."""
    with duckdb.connect(db(kind)) as con:
        try:
            result = con.execute(sql)
            if then:
                result = con.execute(then)
            if result is not None and result.description is not None:
                return [c[0].lower() for c in result.description], [tuple(map(_plain, r)) for r in result.fetchall()]
            problem = "The file must end with a SELECT."
        except duckdb.Error as error:
            problem = f"{_where(kind)}DuckDB says: {' '.join(str(error).split())[:150]}"
    pytest.fail(problem)  # outside the except block: a chained traceback would hide this message


def _same(got, want, tol):
    if isinstance(want, (int, float)) and not isinstance(want, bool):
        return isinstance(got, (int, float)) and not isinstance(got, bool) and math.isclose(got, want, abs_tol=tol)
    return got == want and isinstance(got, bool) == isinstance(want, bool)


def check_sql(rel, reference, kind, ordered=False, tol=1e-4, then=None):
    """The learner's file must return the same table as `reference`. Column order never matters."""
    columns, rows = run_sql((ROOT / rel).read_text(), kind, then)
    want_columns, want_rows = run_sql(reference, kind)
    if sorted(columns) != sorted(want_columns):
        pytest.fail(f"Columns must be {', '.join(want_columns)}. You return {', '.join(columns)}.")
    if len(rows) != len(want_rows):
        pytest.fail(f"{_where(kind)}Expected {len(want_rows)} rows, got {len(rows)}.")
    order = [columns.index(c) for c in want_columns]
    rows = [tuple(r[i] for i in order) for r in rows]
    keys = [i for i in range(len(want_columns)) if all(isinstance(r[i], (str, date)) for r in want_rows)]
    if not ordered:
        rows.sort(key=lambda r: [str(r[i]) for i in keys])
        want_rows.sort(key=lambda r: [str(r[i]) for i in keys])
    for got, want in zip(rows, want_rows):
        for i, name in enumerate(want_columns):
            if not _same(got[i], want[i], tol):
                label = ", ".join(str(want[k]) for k in keys)
                has, needs = ("NULL" if v is None else v for v in (got[i], want[i]))
                pytest.fail(f"{_where(kind)}{f'Row {label}: ' if label else ''}{name} is {has}, expected {needs}.")


def scalar(sql, kind="course"):
    return run_sql(sql, kind)[1][0][0]


def load_yaml(rel):
    data = yaml.safe_load((ROOT / rel).read_text())
    return data if isinstance(data, dict) else pytest.fail(f"{rel} must hold `key: value` lines.")


# --- Streamlit ---

def run_app(rel, kind="course", **env):
    """Start an app with AppTest on one dataset, with empty caches, and return it after its first run."""
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    os.environ.update({"HOMESTAY_DB": db(kind), **env})
    st.cache_data.clear()
    st.cache_resource.clear()
    return no_error(AppTest.from_file(str(ROOT / rel), default_timeout=30).run())


def no_error(at):
    if at.exception:
        pytest.fail(f"The app stopped with: {at.exception[0].message}")
    return at


def widget(at, kind, key):
    """widget(at, "selectbox", "city") finds the widget with that key."""
    found = [w for w in getattr(at, kind) if w.key == key]
    return found[0] if found else pytest.fail(f'Add st.{kind}(..., key="{key}").')


def metric(at, label):
    found = [m for m in at.metric if m.label == label]
    if len(found) != 1:
        pytest.fail(f'The app needs exactly one st.metric with the label "{label}". Found {len(found)}.')
    return found[0]


def number(text):
    """'$1,200,000' -> 1200000.0, '$1.2M' -> 1200000.0, '8.1%' -> 8.1"""
    match = re.search(r"-?\d[\d,]*\.?\d*", str(text))
    if not match:
        pytest.fail(f"{text!r} is not a number.")
    value = float(match.group().replace(",", ""))
    suffix = str(text)[match.end():].strip()[:1].upper()
    return value * {"K": 1e3, "M": 1e6}.get(suffix, 1)


def check_metric(at, label, want, kind="course", tol=0.005):
    """The value on screen must be within half a percent, so $1.20M and $1,200,000 both pass."""
    got = metric(at, label).value
    if not math.isclose(number(got), want, rel_tol=tol, abs_tol=0.005):
        pytest.fail(f"{_where(kind)}{label} shows {got}, expected about {want:,.2f}.")


def charts(at):
    """Return [(vega-lite spec, data)] for every st.altair_chart, in page order."""
    found = []
    for element in at.get("vega_lite_chart"):
        proto = element.proto
        raw = proto.datasets[0].data.data if proto.datasets else proto.data.data
        found.append((json.loads(proto.spec), pa.ipc.open_stream(raw).read_pandas()))
    return found


def one_chart(at):
    found = charts(at)
    return found[0] if len(found) == 1 else pytest.fail(f"The app needs exactly one st.altair_chart. Found {len(found)}.")


def mark(spec):
    value = spec.get("mark")
    return value.get("type") if isinstance(value, dict) else value


def has_text(value):
    """A title may be a string, a list of lines, or {"text": ...}. TODO does not count."""
    text = value.get("text", "") if isinstance(value, dict) else value or ""
    text = " ".join(text) if isinstance(text, list) else str(text)
    return bool(text.strip()) and "TODO" not in text


def zero_based(channel):
    """True when a quantitative axis starts at zero (the default for bars)."""
    scale = channel.get("scale") or {}
    domain = scale.get("domain")
    start = min(domain) if isinstance(domain, list) else scale.get("domainMin", 0)
    return scale.get("zero") is not False and start == 0


def largest_first(channel, data):
    """True when horizontal bars are sorted by revenue, largest first, in any of the ways Altair allows."""
    sort = channel.get("sort")
    ranked = data.sort_values("revenue", ascending=False)[channel["field"]].tolist()
    if isinstance(sort, dict):
        by = (sort.get("field"), sort.get("encoding"))
        return sort.get("order") == "descending" and by in (("revenue", None), (None, "x"))
    if "sort" in channel and sort is None:  # keeps the order of the rows
        return data[channel["field"]].tolist() == ranked
    return sort in ("-x", ranked)
```

## Tests for contributors

`tests/engine/test_solutions.py` walks `curriculum.yaml`. For each exercise it copies the course to a temporary `COURSE_ROOT`, runs the verifier on the scaffold (must fail), on `tests/wrong/` when there is one (must fail) and on `tests/solutions/` (must pass). Build `data/homestay.duckdb` in the copy first; only `build_data` needs it. Set `testpaths = ["tests/engine"]` so that a plain `pytest` does not collect the learner checks.

## Stage 0 — Setup

### `welcome` — lesson — Welcome: from a table to a dashboard people trust

**Goal.** Know what the course builds, how the course window works, and what makes a dashboard trustworthy.
**Outline.** 1. *The last mile*: a warehouse full of clean tables helps nobody until someone can read a number. 2. *What "trust" needs*: one definition, a correct query, a fitting chart, a test, a freshness note, an owner. A table gives the stage for each; freshness and owner are both Stage 8. 3. *The company*: a homestay booking app in Hanoi. Linh (founder) asks questions, An (analyst) answers them, Hoa (marketing lead) and Bao (sales lead) read dashboards. 4. *How the course runs*: two terminal tabs, the keys, `python run_sql.py <file>` for SQL, `streamlit run <file>` for apps, **Ctrl + C** to stop an app. Both tabs need the virtual environment active. 5. *Build the practice database* with `python data/build.py`.
**Diagram.** A path from a table to a dashboard screen with six stops: definition, query, chart, app, test, owner.
**Worked example.** The two commands and their real output: `python data/build.py`, then `python run_sql.py exercises/stage0/build_data.sql` with the box DuckDB prints (`bookings`, `38305`).

### `build_data` — exercise — Build the practice database

**Goal.** Build the database and run a SQL file against it. **Lesson page.** `welcome`. **File.** `exercises/stage0/build_data.sql`

```sql scaffold
-- Build the practice database, then count the bookings by status.
--
-- In fct_bookings, each row is one booking. The status column says paid, pending or cancelled.
--
-- 1. Open a second terminal tab in the course folder, with the virtual environment active.
-- 2. Build the database:         python data/build.py
-- 3. Run this file:              python run_sql.py exercises/stage0/build_data.sql
-- 4. Change the query below so that it returns one row for each status,
--    with the columns status and bookings. Run it again, then press v.

SELECT count(*) AS bookings
FROM fct_bookings;
```
```sql solution
SELECT status, count(*) AS bookings
FROM fct_bookings
GROUP BY status;
```
**Check.** (1) `data/homestay.duckdb` exists and has as many bookings as a fresh build. (2) The file returns three rows: cancelled 3,064, paid 34,118, pending 1,123. The untouched file fails (2) because it has no `status` column.
```python test
import duckdb
import pytest

from verifier.checks import KINDS, ROOT, check_sql, scalar


def test_database_is_built():
    path = ROOT / "data" / "homestay.duckdb"
    if not path.exists():
        pytest.fail("data/homestay.duckdb is missing. Run: python data/build.py")
    with duckdb.connect(str(path), read_only=True) as con:
        rows = con.execute("SELECT count(*) FROM fct_bookings").fetchall()[0][0]
    if rows != scalar("SELECT count(*) FROM fct_bookings"):
        pytest.fail("The database has changed. Build it again: python data/build.py")


@pytest.mark.parametrize("kind", KINDS)
def test_one_row_per_status(kind):
    check_sql("exercises/stage0/build_data.sql",
              "SELECT status, count(*) AS bookings FROM fct_bookings GROUP BY status", kind)
```
**Hints.** 1. Two parts: the file `data/homestay.duckdb` must exist, and the query must return three rows. Look at which part failed. 2. To get one row for each status, put `status` in the `SELECT` list and group by it. 3. `SELECT status, count(*) AS bookings FROM fct_bookings GROUP BY status;`

### `meet_the_tables` — lesson — Meet the tables

**Goal.** Know the grain of each practice table, because every metric starts with "one row is one what?".
**Outline.** 1. *Grain*: the thing one row stands for. 2. *The three modeled tables*: `fct_bookings` (one booking), `fct_visits` (one channel on one day), `dim_listings` (one homestay). Column lists as in this spec's Dataset section. 3. *Facts and dimensions* in one paragraph: facts are events you add up, dimensions describe them. 4. *Three statuses*: paid, pending, cancelled. 5. *The other tables* (`dash_daily_revenue`, `dashboard_catalog`, `tool_scores`, `tool_weights`) are used in Stages 7 to 9. 6. *A Streamlit app in five lines*: `st.title`, `st.metric`, `streamlit run`, open `http://localhost:8501`, `Ctrl + C`.
**Diagram.** The three tables as boxes with their grain written above each, `listing_id` joining bookings to listings, and `channel` + day joining bookings to visits (drawn as "many bookings for one visits row").
**Worked example.** The first three rows of `fct_bookings` (bookings 1, 2 and 3 are direct, paid, 2025-01-01, for 600, 180 and 1150 dollars) and of `fct_visits` (direct 141, search 401, social 366, partner 59).

### `hello_app` — exercise — Your first Streamlit page

**Goal.** Start a Streamlit app and show one real number. **Lesson page.** `meet_the_tables`. **File.** `exercises/stage0/hello_app.py`

```python scaffold
"""Your first Streamlit page.

1. In your second tab, run:  streamlit run exercises/stage0/hello_app.py
   A browser tab opens. If it does not, open http://localhost:8501 yourself.
2. Add a page title with st.title: Homestay
3. Add a metric with st.metric. Label: Listings. Value: the variable `listings`.
4. Save the file. In the browser, choose Rerun. Press Ctrl + C in the terminal to stop the app.
5. Press v in the course tab to check your work.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")  # the checker sets HOMESTAY_DB

with duckdb.connect(DB, read_only=True) as con:
    listings = con.execute("SELECT count(*) FROM dim_listings").fetchone()[0]

# TODO: the title

# TODO: the metric
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    listings = con.execute("SELECT count(*) FROM dim_listings").fetchone()[0]

st.title("Homestay")
st.metric("Listings", listings)
```
**Check.** AppTest runs the app. It needs a title that reads `Homestay` and one metric `Listings` that shows 120, and 90 on a copy with fewer listings. The untouched file shows an empty page and fails both.
```python test
import shutil

import duckdb
import pytest

from verifier.checks import check_metric, db, metric, number, run_app, scalar

APP = "exercises/stage0/hello_app.py"


def test_title():
    at = run_app(APP)
    if [t.value.strip() for t in at.title] != ["Homestay"]:
        pytest.fail('Add one title: st.title("Homestay").')


def test_listings_metric():
    check_metric(run_app(APP), "Listings", scalar("SELECT count(*) FROM dim_listings"))


def test_number_comes_from_the_database(tmp_path):
    copy = shutil.copy(db(), tmp_path / "fewer.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("DELETE FROM dim_listings WHERE listing_id > 90")
    if number(metric(run_app(APP, HOMESTAY_DB=str(copy)), "Listings").value) != 90:
        pytest.fail("Pass the variable `listings` as the value, not a typed number.")
```
**Hints.** 1. Streamlit draws what you call, from top to bottom. The two TODO lines need one call each. 2. `st.title` takes the text. `st.metric` takes a label first and a value second. 3. `st.title("Homestay")` and `st.metric("Listings", listings)`.

**Quiz topics.** What makes a dashboard trustworthy; the grain of `fct_bookings`; the grain of `fct_visits`; fact or dimension; the three statuses; what `streamlit run` does; how to stop an app; why the database file is built, not downloaded.

## Stage 1 — One metric, one definition

### `metrics_drift` — lesson — Two dashboards, two revenues

**Goal.** See how two correct queries give two numbers for the same metric.
**Outline.** 1. *The meeting*: Hoa's marketing dashboard says revenue for March 2026 is 1.20M. Bao's sales dashboard says 1.35M. Linh asks which one is right. 2. *Read both queries*: Hoa sums `status = 'paid'`; Bao sums `status IN ('paid', 'pending')`. 3. *Nobody is wrong*: they defined revenue differently. The gap is the pending amount, 0.15M. This is **metric drift**. 4. *Reconcile first*: list every status, its amount, and who counts it. Do not argue about a total before you can explain the gap. 5. *SQL you need*: `sum(amount) FILTER (WHERE ...)` puts two totals in one row.
**Diagram.** Two dashboard screens, 1.20M and 1.35M, above one shared bar split into paid 1.20M and pending 0.15M, with a bracket for what each team counts.
**Worked example.** The same comparison for January 2026, paid only (1,333,160), so the exercise is not given away.

### `reproduce_both` — exercise — Reproduce both numbers

**Goal.** Get both teams' numbers from one query. **Lesson page.** `metrics_drift`. **File.** `exercises/stage1/reproduce_both.sql`

```sql scaffold
-- Hoa says revenue for March 2026 is 1.20M. Bao says 1.35M.
--
-- Return ONE row with two columns:
--   marketing_revenue   paid bookings only
--   sales_revenue       paid and pending bookings
-- Both are for bookings created from 2026-03-01 to 2026-03-31, both days included.
--
-- Run it:  python run_sql.py exercises/stage1/reproduce_both.sql
-- Check it: save, then press v in the course tab.

SELECT
    sum(amount) AS marketing_revenue,  -- TODO: count paid bookings only
    sum(amount) AS sales_revenue       -- TODO: count paid and pending bookings
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31';
```
```sql solution
SELECT
    sum(amount) FILTER (WHERE status = 'paid') AS marketing_revenue,
    sum(amount) FILTER (WHERE status IN ('paid', 'pending')) AS sales_revenue
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31';
```
**Check.** The row must be 1,200,000 and 1,350,000. On the second dataset it must be 900,000 and 990,000. The untouched file returns 1,454,630 twice because it counts cancelled bookings.
```sql wrong
SELECT 1200000 AS marketing_revenue, 1350000 AS sales_revenue;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_both_revenues(kind):
    check_sql("exercises/stage1/reproduce_both.sql", """
        SELECT sum(CASE WHEN status = 'paid' THEN amount END) AS marketing_revenue,
               sum(CASE WHEN status <> 'cancelled' THEN amount END) AS sales_revenue
        FROM fct_bookings WHERE created_at >= '2026-03-01' AND created_at < '2026-04-01'""", kind)
```
**Hints.** 1. Each column needs its own rule for `status`, so one `WHERE` for the whole query is not enough. 2. `sum(amount) FILTER (WHERE status = 'paid')` adds up only the paid rows. 3. The second column is `sum(amount) FILTER (WHERE status IN ('paid', 'pending')) AS sales_revenue`.

### `explain_the_gap` — exercise — Explain the gap

**Goal.** Break a total into the parts each team counts. **Lesson page.** `metrics_drift`. **File.** `exercises/stage1/explain_the_gap.sql`

```sql scaffold
-- Show Linh where the 0.15M comes from.
--
-- Return one row for each status in March 2026, with four columns:
--   status
--   amount         the sum of amount for that status
--   in_marketing   true when Hoa's rule counts this status (paid)
--   in_sales       true when Bao's rule counts this status (paid, pending)
--
-- Run it:  python run_sql.py exercises/stage1/explain_the_gap.sql
-- Check it: save, then press v in the course tab.

SELECT
    status,
    sum(amount) AS amount
    -- TODO: in_marketing
    -- TODO: in_sales
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status;
```
```sql solution
SELECT
    status,
    sum(amount) AS amount,
    status = 'paid' AS in_marketing,
    status IN ('paid', 'pending') AS in_sales
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status;
```
**Check.** Three rows: paid 1,200,000 true true; pending 150,000 false true; cancelled 104,630 false false. The flags must be booleans, not text. The untouched file fails because two columns are missing.
```sql wrong
SELECT status, sum(amount) AS amount, status = 'paid' AS in_marketing, true AS in_sales
FROM fct_bookings
WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
GROUP BY status;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_gap_by_status(kind):
    check_sql("exercises/stage1/explain_the_gap.sql", """
        SELECT status, sum(amount) AS amount, status = 'paid' AS in_marketing, status <> 'cancelled' AS in_sales
        FROM fct_bookings WHERE created_at >= '2026-03-01' AND created_at < '2026-04-01' GROUP BY status""", kind)
```
**Hints.** 1. A comparison such as `status = 'paid'` is itself a value: true or false. You can select it. 2. Write the comparison, then `AS in_marketing`. Remember the comma after `amount`. 3. `status = 'paid' AS in_marketing, status IN ('paid', 'pending') AS in_sales`

### `metric_anatomy` — lesson — The parts of a metric definition

**Goal.** Name the parts a metric definition needs so that two people cannot read it differently.
**Outline.** 1. *A name is not a definition.* 2. *The parts*: expression, table, filter, time column, unit, description, owner. 3. *The time column matters*: booking date, payment date and stay date can put one booking in three different months (a made-up booking, since `fct_bookings` has only `created_at`). This course uses the booking date `created_at`. 4. *Where the definition lives*: one view, one semantic layer (a tool that stores metric definitions and writes the SQL) or one YAML file. The place matters less than there being one. 5. *A view as the shared definition*: `CREATE OR REPLACE VIEW ... AS SELECT ...`. In DuckDB write `AS` before an alias such as `day`: `created_at AS day`. Without `AS` it is a syntax error, because `day` is a keyword. 6. *Changing a definition*: announce it, date it, and say what past numbers do.
**Diagram.** One definition card with the seven labelled parts, and two dashboards reading from it, both showing 1.20M.
**Worked example.** A filled-in definition card for *social visits* (`sum(visits)`, `fct_visits`, `channel = 'social'`, `visit_date`, visits, Hoa), so the exercise is not given away.

### `metric_spec` — exercise — Write the definition card

**Goal.** Write a definition complete enough for a program to compute the metric from it. **Lesson page.** `metric_anatomy`. **File.** `exercises/stage1/metric_spec.yml`

```yaml scaffold
# The team agreed: revenue means paid bookings only, by booking date.
#
# Fill in every TODO. The checker builds this query from your card and runs it:
#   SELECT <expression> FROM <table> WHERE (<filter>) AND <time_column> BETWEEN ... AND ...
# filter: a SQL condition, without the word WHERE.
# description: one full sentence that says which statuses are left out.
# owner: the person to ask. Use An.
#
# Check it: save the file, then press v in the course tab.

name: paid_revenue
description: TODO
expression: sum(amount)
table: fct_bookings
filter: TODO
time_column: TODO
unit: USD
owner: TODO
```
```yaml solution
name: paid_revenue
description: Sum of amount for paid bookings, by booking date. Pending and cancelled bookings are left out.
expression: sum(amount)
table: fct_bookings
filter: status = 'paid'
time_column: created_at
unit: USD
owner: An
```
**Check.** No value is empty or still `TODO`. The owner is `An`. The description names both `pending` and `cancelled`. The query built from the card returns 1,200,000 for March 2026 and 1,333,160 for January 2026, and the matching totals on the second dataset. The untouched file fails on the first `TODO`.
```yaml wrong
name: paid_revenue
description: Revenue. Pending and cancelled bookings are left out.
expression: sum(amount)
table: fct_bookings
filter: status <> 'cancelled'
time_column: created_at
unit: USD
owner: An
```
```python test
import pytest

from verifier.checks import KINDS, load_yaml, scalar

FIELDS = ["name", "description", "expression", "table", "filter", "time_column", "unit", "owner"]


def card():
    spec = load_yaml("exercises/stage1/metric_spec.yml")
    for field in FIELDS:
        if not str(spec.get(field) or "").strip() or "TODO" in str(spec[field]):
            pytest.fail(f"Fill in `{field}`.")
    if str(spec["filter"]).lower().startswith("where"):
        pytest.fail("Write `filter` without the word WHERE. The checker adds it.")
    return spec


def test_description_and_owner():
    spec = card()
    if spec["owner"].strip().lower() != "an":
        pytest.fail("Set `owner` to An.")
    if not all(word in spec["description"].lower() for word in ("pending", "cancelled")):
        pytest.fail("Say in `description` that pending and cancelled bookings are left out.")


@pytest.mark.parametrize("kind", KINDS)
def test_card_computes_revenue(kind):
    s = card()
    for start, end in (("2026-01-01", "2026-01-31"), ("2026-03-01", "2026-03-31")):
        window = f"BETWEEN DATE '{start}' AND DATE '{end}'"
        got = scalar(f"SELECT {s['expression']} FROM {s['table']} WHERE ({s['filter']}) AND {s['time_column']} {window}", kind)
        want = scalar(f"SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND created_at {window}", kind)
        if got != want:
            pytest.fail(f"From {start} your card gives {got}, expected {want}. Check `filter` and `time_column`.")
```
**Hints.** 1. The filter is the part Hoa and Bao disagreed on. The time column is the date the booking was made. 2. `filter` holds a SQL condition without the word `WHERE`. `time_column` holds a column name from `fct_bookings`. 3. `filter: status = 'paid'`, `time_column: created_at`, `owner: An`, and a description that ends "Pending and cancelled bookings are left out."

### `define_once` — exercise — Put the definition in one view

**Goal.** Turn the definition into a view that every dashboard can read. **Lesson page.** `metric_anatomy`. **File.** `exercises/stage1/define_once.sql`

```sql scaffold
-- Give both dashboards one place to read revenue from.
--
-- Create the view metric_daily_revenue with one row for each day and city, and three columns:
--   day        the booking date
--   city       from dim_listings
--   revenue    paid revenue
-- A day and city without paid bookings has no row.
--
-- To look at the view, add a SELECT on it at the end of this file and run it.
--
-- Run it:  python run_sql.py exercises/stage1/define_once.sql
-- Check it: save, then press v in the course tab.

CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT
    created_at AS day,
    sum(amount) AS revenue   -- TODO: paid bookings only, and one row for each city too
FROM fct_bookings
GROUP BY day;
```
```sql solution
CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT
    b.created_at AS day,
    l.city,
    sum(b.amount) AS revenue
FROM fct_bookings AS b
JOIN dim_listings AS l USING (listing_id)
WHERE b.status = 'paid'
GROUP BY day, l.city;
```
**Check.** The checker runs the file, then selects everything from `metric_daily_revenue` and compares every row with its own query. It must be a view, not a table. The untouched view has no `city`. A view without the paid rule returns other amounts.
```sql wrong
CREATE OR REPLACE VIEW metric_daily_revenue AS
SELECT created_at AS day, city, sum(amount) AS revenue
FROM fct_bookings JOIN dim_listings USING (listing_id)
WHERE status <> 'cancelled' GROUP BY day, city;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql, scalar


@pytest.mark.parametrize("kind", KINDS)
def test_view_holds_paid_revenue(kind):
    check_sql("exercises/stage1/define_once.sql", """
        SELECT created_at AS day, city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid' GROUP BY ALL""",
              kind, then="SELECT * FROM metric_daily_revenue")
    if not scalar("SELECT count(*) FROM duckdb_views() WHERE view_name = 'metric_daily_revenue'", kind):
        pytest.fail("Create metric_daily_revenue as a view: CREATE OR REPLACE VIEW ... AS SELECT ...")
```
**Hints.** 1. Two changes: a join to get the city, and a filter for the paid rule. The filter belongs inside the view, so nobody has to remember it. 2. `JOIN dim_listings USING (listing_id)` brings in `city`. Add `city` to both `SELECT` and `GROUP BY`. 3. After the join add `WHERE status = 'paid'`, then `GROUP BY day, city`.

**Quiz topics.** Metric drift; why 1.20M and 1.35M are both correct; the parts of a definition; why the time column matters; where a definition should live; reconciling before arguing; `FILTER (WHERE ...)`; what a view stores.

## Stage 2 — Queries that stay right

### `additive_or_not` — lesson — Three kinds of metric

**Goal.** Tell additive, ratio and distinct-count metrics apart, and know which ones you may sum.
**Outline.** 1. *Additive*: revenue and bookings add up over days and cities. 2. *Ratios*: average booking value and conversion. Divide the totals; never average the averages. 3. *Distinct counts*: active guests. A guest who books in January and in March is one guest in the quarter, but counts in both months. 4. *Fan-out*: joining two fact tables multiplies rows. Group each to the same grain first, then join. 5. *Dividing by zero*: DuckDB returns `inf` for `1/0` and `nan` for `0/0`, not an error. Write `x / nullif(y, 0)` to get `NULL`.
**Diagram.** Two small fact tables joined on day and channel: one visits row of 141 (partner, 2025-12-12, 10 paid bookings) drawn twice next to two of its bookings, with the wrong sum 282 crossed out.
**Worked example.** For Q4 2025, so the exercise is not given away: paid guests by month are 1,850, 1,950 and 1,955. They add up to 5,755, but the quarter has 3,901 guests.

### `average_booking_value` — exercise — Average booking value

**Goal.** Compute a ratio from totals. **Lesson page.** `additive_or_not`. **File.** `exercises/stage2/average_booking_value.sql`

```sql scaffold
-- Average booking value (ABV) = paid revenue / paid bookings.
--
-- Return one row for each city for Q1 2026 (January to March), with the columns:
--   city, paid_bookings, revenue, avg_booking_value
-- The query below averages three monthly averages. A quiet month then weighs as much as a
-- busy one. Rewrite it so that avg_booking_value is the quarter's revenue / the quarter's bookings.
--
-- Run it:  python run_sql.py exercises/stage2/average_booking_value.sql
-- Check it: save, then press v in the course tab.

WITH monthly AS (
    SELECT
        city,
        date_trunc('month', created_at) AS month,
        count(*) AS paid_bookings,
        sum(amount) AS revenue,
        sum(amount) / count(*) AS avg_booking_value
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY city, month
)
SELECT
    city,
    sum(paid_bookings) AS paid_bookings,
    sum(revenue) AS revenue,
    avg(avg_booking_value) AS avg_booking_value  -- TODO: this is an average of averages
FROM monthly
GROUP BY city;
```
```sql solution
SELECT
    city,
    count(*) AS paid_bookings,
    sum(amount) AS revenue,
    sum(amount) / count(*) AS avg_booking_value
FROM fct_bookings
JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY city;
```
**Check.** Six rows. Rounding to two decimals is fine (tolerance 0.0051). The untouched file has the right bookings and revenue but the wrong average in every city.
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_quarter_abv_by_city(kind):
    check_sql("exercises/stage2/average_booking_value.sql", """
        SELECT city, count(*) AS paid_bookings, sum(amount) AS revenue, avg(amount) AS avg_booking_value
        FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN '2026-01-01' AND '2026-03-31' GROUP BY city""", kind, tol=0.0051)
```
**Hints.** 1. The totals for bookings and revenue are already right. Only the last column mixes levels. 2. Divide the two totals: revenue for the quarter by bookings for the quarter. 3. Replace the last column with `sum(revenue) / sum(paid_bookings) AS avg_booking_value`.

### `conversion_rate` — exercise — Conversion without a fan-out

**Goal.** Join two facts at the same grain and survive a zero. **Lesson page.** `additive_or_not`. **File.** `exercises/stage2/conversion_rate.sql`

```sql scaffold
-- Conversion = paid bookings / visits.
--
-- Return one row for each day and channel from 2026-03-02 (a Monday) to 2026-03-08, 28 rows:
--   visit_date, channel, visits, paid_bookings, conversion
--
-- Two things are wrong below.
-- 1. fct_visits has one row for each day and channel, but many bookings match it, so visits is
--    counted once for each booking. Count the bookings by day and channel first, then join.
-- 2. Partner sites send no traffic on Mondays. That row must still appear, with 0 visits,
--    0 paid bookings and a conversion of NULL.
--
-- Run it:  python run_sql.py exercises/stage2/conversion_rate.sql
-- Check it: save, then press v in the course tab.

SELECT
    v.visit_date,
    v.channel,
    sum(v.visits) AS visits,
    count(*) AS paid_bookings,
    count(*) / sum(v.visits) AS conversion
FROM fct_visits AS v
JOIN fct_bookings AS b ON b.created_at = v.visit_date AND b.channel = v.channel
WHERE b.status = 'paid'
  AND v.visit_date BETWEEN DATE '2026-03-02' AND DATE '2026-03-08'
GROUP BY v.visit_date, v.channel;
```
```sql solution
WITH paid AS (
    SELECT created_at, channel, count(*) AS paid_bookings
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY created_at, channel
)
SELECT
    v.visit_date,
    v.channel,
    v.visits,
    coalesce(p.paid_bookings, 0) AS paid_bookings,
    coalesce(p.paid_bookings, 0) / nullif(v.visits, 0) AS conversion
FROM fct_visits AS v
LEFT JOIN paid AS p ON p.created_at = v.visit_date AND p.channel = v.channel
WHERE v.visit_date BETWEEN DATE '2026-03-02' AND DATE '2026-03-08';
```
**Check.** 28 rows, conversion within 0.0001. The untouched file returns 27 rows, because the inner join drops partner on Monday. An answer without `nullif` returns `nan` there and fails.
```sql wrong
WITH paid AS (
    SELECT created_at, channel, count(*) AS n FROM fct_bookings WHERE status = 'paid' GROUP BY ALL
)
SELECT v.visit_date, v.channel, v.visits, coalesce(n, 0) AS paid_bookings, coalesce(n, 0) / v.visits AS conversion
FROM fct_visits AS v LEFT JOIN paid AS p ON p.created_at = v.visit_date AND p.channel = v.channel
WHERE v.visit_date BETWEEN DATE '2026-03-02' AND DATE '2026-03-08';
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_daily_conversion_by_channel(kind):
    check_sql("exercises/stage2/conversion_rate.sql", """
        SELECT visit_date, v.channel, visits, count(b.booking_id) AS paid_bookings,
               CASE WHEN visits > 0 THEN count(b.booking_id) / visits END AS conversion
        FROM fct_visits v LEFT JOIN fct_bookings b
          ON b.created_at = v.visit_date AND b.channel = v.channel AND b.status = 'paid'
        WHERE visit_date BETWEEN '2026-03-02' AND '2026-03-08' GROUP BY visit_date, v.channel, visits""", kind)
```
**Hints.** 1. Fix the grain before you join: make a small table of paid bookings with one row for each day and channel. 2. Start from `fct_visits` and use `LEFT JOIN`, so a day without bookings stays. `coalesce(x, 0)` turns the missing count into 0. 3. `coalesce(p.paid_bookings, 0) / nullif(v.visits, 0) AS conversion`, with `paid` as a `WITH` query grouped by `created_at, channel`.

### `active_guests` — exercise — Active guests

**Goal.** Count people once for each period instead of adding distinct counts. **Lesson page.** `additive_or_not`. **File.** `exercises/stage2/active_guests.sql`

```sql scaffold
-- An active guest is a user_id with at least one paid booking in the period.
--
-- Return four rows with the columns period and guests:
--   2026-01, 2026-02, 2026-03, and 2026-Q1 for the whole quarter.
-- The query below gives the three months. Add the quarter with UNION ALL.
-- Adding up the three months is wrong: a guest who booked in two months would count twice.
--
-- Run it:  python run_sql.py exercises/stage2/active_guests.sql
-- Check it: save, then press v in the course tab.

SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY period;
```
```sql solution
SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
GROUP BY period
UNION ALL
SELECT '2026-Q1' AS period, count(DISTINCT user_id) AS guests
FROM fct_bookings
WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31';
```
**Check.** Four rows: 2,064, 1,667, 1,989 and 3,906. The untouched file has three rows. A sum of the months gives 5,720 and fails.
```sql wrong
WITH m AS (
    SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY period
)
SELECT * FROM m UNION ALL SELECT '2026-Q1', sum(guests) FROM m;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_guests_by_month_and_quarter(kind):
    check_sql("exercises/stage2/active_guests.sql", """
        WITH b AS (SELECT * FROM fct_bookings WHERE status = 'paid' AND created_at >= '2026-01-01')
        SELECT strftime(created_at, '%Y-%m') AS period, count(DISTINCT user_id) AS guests FROM b GROUP BY period
        UNION ALL SELECT '2026-Q1', count(DISTINCT user_id) FROM b""", kind)
```
**Hints.** 1. The quarter needs its own count over all three months of bookings. It cannot come from the monthly counts. 2. Write a second `SELECT` with the same `WHERE` and no `GROUP BY`. Its first column is the text `'2026-Q1'`. 3. Put `UNION ALL` between the queries, then `SELECT '2026-Q1' AS period, count(DISTINCT user_id) AS guests FROM fct_bookings WHERE ...`. Only the last query ends with a semicolon.

### `compare_periods` — lesson — Compare periods fairly

**Goal.** Choose a fair comparison and avoid the two usual traps: short months and missing days.
**Outline.** 1. *A number alone says nothing*: compare it with last month or with the same month last year. 2. *The change*: `(this - last) / last`. 3. *`lag()`* reads the row before. The first row has nothing before it, so its change is `NULL`, not 0. 4. *Fair periods*: February has 28 days and January has 31. A month that is not finished is not comparable with a full one. 5. *Seasons*: last year's March is often the better partner for this March. 6. *Missing days*: `GROUP BY day` returns no row for a day without bookings, so a chart draws a line straight over the gap. Make a list of all days with `generate_series` and `LEFT JOIN` to it.
**Diagram.** Two line charts of Hue in March 2026: the first skips days without bookings, the second drops to zero on them.
**Worked example.** Paid revenue March 2026 against March 2025: 1,200,000 against 847,760, up 41.5%. Against February 2026 (1,020,600) it is up 17.6%, but only about 6% per day (31 days against 28).

### `month_over_month` — exercise — Month over month

**Goal.** Compute a change against the row before. **Lesson page.** `compare_periods`. **File.** `exercises/stage2/month_over_month.sql`

```sql scaffold
-- Return paid revenue for each month in the data (15 rows, oldest first), with the columns:
--   month            the first day of the month
--   revenue          paid revenue
--   previous         paid revenue of the month before (NULL for the first month)
--   change_pct       the change in percent, for example 17.6 (NULL for the first month)
--
-- Run it:  python run_sql.py exercises/stage2/month_over_month.sql
-- Check it: save, then press v in the course tab.

SELECT
    date_trunc('month', created_at) AS month,
    sum(amount) AS revenue
    -- TODO: previous, with lag(...) OVER (ORDER BY ...)
    -- TODO: change_pct
FROM fct_bookings
WHERE status = 'paid'
GROUP BY month
ORDER BY month;
```
```sql solution
WITH monthly AS (
    SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY month
)
SELECT
    month,
    revenue,
    lag(revenue) OVER (ORDER BY month) AS previous,
    100.0 * (revenue - lag(revenue) OVER (ORDER BY month)) / lag(revenue) OVER (ORDER BY month) AS change_pct
FROM monthly
ORDER BY month;
```
**Check.** 15 rows in order, oldest first. `change_pct` may be rounded to one decimal (tolerance 0.051). A share such as 0.176 fails. The untouched file fails because two columns are missing.
```sql wrong
WITH m AS (
    SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
    FROM fct_bookings WHERE status = 'paid' GROUP BY month
)
SELECT month, revenue, lag(revenue) OVER (ORDER BY month) AS previous,
       100.0 * (revenue - previous) / revenue AS change_pct
FROM m ORDER BY month;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_monthly_change(kind):
    check_sql("exercises/stage2/month_over_month.sql", """
        WITH m AS (SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
                   FROM fct_bookings WHERE status = 'paid' GROUP BY month)
        SELECT t.month, t.revenue, p.revenue AS previous, (t.revenue / p.revenue - 1) * 100 AS change_pct
        FROM m t LEFT JOIN m p ON p.month = t.month - INTERVAL 1 MONTH ORDER BY t.month""",
              kind, ordered=True, tol=0.051)
```
**Hints.** 1. Do it in two steps: first one row for each month in a `WITH` query, then compare each row with the one before it. 2. `lag(revenue) OVER (ORDER BY month)` is the month before. The change is the difference divided by that earlier value. 3. `100.0 * (revenue - lag(revenue) OVER (ORDER BY month)) / lag(revenue) OVER (ORDER BY month) AS change_pct`

### `missing_days` — exercise — Show the days with nothing

**Goal.** Return a row for every day, including days with no bookings. **Lesson page.** `compare_periods`. **File.** `exercises/stage2/missing_days.sql`

```sql scaffold
-- Hue is the smallest city. On some days nobody books there.
--
-- Return one row for each day of Q1 2026 (90 rows) for Hue, with the columns:
--   day        2026-01-01 to 2026-03-31, no day missing
--   revenue    paid revenue in Hue on that day, 0 when there is none
-- The `days` query already lists every day. Join the bookings to it.
--
-- Run it:  python run_sql.py exercises/stage2/missing_days.sql
-- Check it: save, then press v in the course tab.

WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
)
-- TODO: start from `days`
SELECT created_at AS day, sum(amount) AS revenue
FROM fct_bookings
JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND city = 'Hue' AND created_at >= DATE '2026-01-01'
GROUP BY created_at;
```
```sql solution
WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
),
hue AS (
    SELECT created_at, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue'
    GROUP BY created_at
)
SELECT days.day, coalesce(hue.revenue, 0) AS revenue
FROM days
LEFT JOIN hue ON hue.created_at = days.day;
```
**Check.** 90 rows, and 0 rather than `NULL` on empty days. The untouched file has fewer rows. A `LEFT JOIN` with the city filter in `WHERE` drops the empty days again and fails.
```sql wrong
WITH days AS (
    SELECT unnest(generate_series(DATE '2026-01-01', DATE '2026-03-31', INTERVAL 1 DAY))::DATE AS day
)
SELECT days.day, coalesce(sum(amount), 0) AS revenue
FROM days
LEFT JOIN fct_bookings AS b ON b.created_at = days.day
LEFT JOIN dim_listings USING (listing_id)
WHERE status = 'paid' AND city = 'Hue'
GROUP BY days.day;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_every_day_has_a_row(kind):
    check_sql("exercises/stage2/missing_days.sql", """
        SELECT d.day, coalesce((SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
                                WHERE status = 'paid' AND city = 'Hue' AND created_at = d.day), 0) AS revenue
        FROM (SELECT DISTINCT visit_date AS day FROM fct_visits WHERE visit_date >= '2026-01-01') d""", kind)
```
**Hints.** 1. The list of days must be the left side of a `LEFT JOIN`. The bookings are the right side. 2. A `WHERE` on `city` after the join removes the empty days again. Put the Hue query in its own `WITH` step first. 3. `SELECT days.day, coalesce(hue.revenue, 0) AS revenue FROM days LEFT JOIN hue ON hue.created_at = days.day`

**Quiz topics.** Additive, ratio or distinct; average of averages; fan-out; `nullif` and what DuckDB returns for `1/0`; why monthly guests do not add up; `lag()` on the first row; comparing months of different length; why `GROUP BY` hides empty days.

## Stage 3 — Metric trees

### `metric_trees` — lesson — Break a metric into branches

**Goal.** Split a metric into parts that multiply back to it, and use the parts to find what changed.
**Outline.** 1. *Why did it move?* A total cannot answer that. 2. *The tree*: revenue = visits × conversion × average booking value. 3. *The parts must multiply back exactly*: visits × (bookings / visits) × (revenue / bookings). If they do not, a filter differs between two branches. 4. *Walk the tree*: compare each branch between two periods, follow the one that moved most, then split that branch by channel or city. 5. *Relative change*: compare percentages, because the branches have different units. 6. *What a tree cannot do*: it shows where a number moved, not why.
**Diagram.** The tree: revenue at the top, three branches under it, and conversion split again into four channels.
**Worked example.** January to March 2026 by hand: visits 63,779 to 66,906 (+4.9%), conversion 4.62% to 4.15% (-10.1%), average booking value 452.38 to 431.81 (-4.5%), revenue 1,333,160 to 1,200,000 (-10.0%).

### `build_the_tree` — exercise — Query the tree

**Goal.** Put a metric and its three branches in one table. **Lesson page.** `metric_trees`. **File.** `exercises/stage3/build_the_tree.sql`

```sql scaffold
-- Return one row for each month of 2026 (January, February, March), with the columns:
--   month               the first day of the month
--   visits              from fct_visits, all channels
--   conversion          paid bookings / visits
--   avg_booking_value   paid revenue / paid bookings
--   revenue             paid revenue
-- visits * conversion * avg_booking_value must equal revenue in every row.
-- Do not round.
--
-- Run it:  python run_sql.py exercises/stage3/build_the_tree.sql
-- Check it: save, then press v in the course tab.

WITH traffic AS (
    SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits
    FROM fct_visits
    WHERE visit_date >= DATE '2026-01-01'
    GROUP BY month
),
sales AS (
    SELECT date_trunc('month', created_at) AS month, count(*) AS bookings, sum(amount) AS revenue
    FROM fct_bookings
    WHERE created_at >= DATE '2026-01-01'  -- TODO: something is missing here
    GROUP BY month
)
SELECT month, visits, revenue  -- TODO: add conversion and avg_booking_value
FROM traffic
JOIN sales USING (month);
```
```sql solution
WITH traffic AS (
    SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits
    FROM fct_visits
    WHERE visit_date >= DATE '2026-01-01'
    GROUP BY month
),
sales AS (
    SELECT date_trunc('month', created_at) AS month, count(*) AS bookings, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at >= DATE '2026-01-01'
    GROUP BY month
)
SELECT
    month,
    visits,
    bookings / visits AS conversion,
    revenue / bookings AS avg_booking_value,
    revenue
FROM traffic
JOIN sales USING (month);
```
**Check.** Three rows within 0.0001 of the checker's query. The untouched file misses two columns. Adding them without the paid rule gives a tree that still multiplies back but to the wrong revenue, and fails.
```sql wrong
SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits, 0.0462 AS conversion,
       452.38 AS avg_booking_value, 1333160 AS revenue
FROM fct_visits WHERE visit_date >= DATE '2026-01-01' GROUP BY month;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_tree_by_month(kind):
    check_sql("exercises/stage3/build_the_tree.sql", """
        WITH s AS (SELECT date_trunc('month', created_at) AS month, count(*) AS n, sum(amount) AS revenue
                   FROM fct_bookings WHERE status = 'paid' GROUP BY month),
             t AS (SELECT date_trunc('month', visit_date) AS month, sum(visits) AS visits FROM fct_visits GROUP BY month)
        SELECT month, visits, n / visits AS conversion, revenue / n AS avg_booking_value, revenue
        FROM s JOIN t USING (month) WHERE month >= '2026-01-01'""", kind)
```
**Hints.** 1. Which bookings count as revenue? The team already agreed on that in Stage 1. 2. Both ratios come from columns you already have: `bookings`, `visits` and `revenue`. 3. Add `status = 'paid' AND` to the `sales` filter, then select `bookings / visits AS conversion` and `revenue / bookings AS avg_booking_value`.

### `find_the_branch` — exercise — Find what moved in February

**Goal.** Walk a tree from a falling total to the part that caused it. **Lesson page.** `metric_trees`. **File.** `exercises/stage3/find_the_branch.yml`

```yaml scaffold
# Paid revenue fell from 1,333,160 in January 2026 to 1,020,600 in February 2026. Find out where.
#
# 1. Compare visits, conversion and average booking value between the two months (one row per
#    month: visits, paid bookings / visits, paid revenue / paid bookings).
#    Write the branch with the largest relative change.
# 2. Split that branch by channel (direct, partner, search, social) for both months.
#    Write the channel that changed most, and its value in each month.
#    Write rates as shares with four decimals, for example 0.0123.
#
# Use any SQL you like. A scratch file named scratch.sql is ignored by git.
#
# Check it: save the file, then press v in the course tab.

branch: TODO          # visits, conversion or avg_booking_value
channel: TODO
january_value: TODO
february_value: TODO
```
```yaml solution
branch: conversion
channel: social
january_value: 0.0326
february_value: 0.0130
```
**Check.** `branch` is `conversion` (it fell 17.0%; visits fell 7.2% and average booking value 0.5%). `channel` is `social`. The two values are within 0.0002 of 794 / 24,387 and 294 / 22,657. Written answers can only be checked on the course dataset, so this item does not use the second one. The untouched file fails on `TODO`.
```yaml wrong
branch: visits
channel: social
january_value: 0.0326
february_value: 0.0130
```
```python test
import pytest

from verifier.checks import load_yaml, scalar


def answers():
    return load_yaml("exercises/stage3/find_the_branch.yml")


def test_branch():
    if str(answers().get("branch")).strip().lower() != "conversion":
        pytest.fail("`branch` is not the one that moved most. Compare the change in percent, not in units.")


def test_channel():
    if str(answers().get("channel")).strip().lower() != "social":
        pytest.fail("`channel` is not the one that moved most. Split the branch by channel for both months.")


@pytest.mark.parametrize("field, month", [("january_value", 1), ("february_value", 2)])
def test_channel_values(field, month):
    want = scalar(f"""
        SELECT (SELECT count(*) FROM fct_bookings WHERE status = 'paid' AND channel = 'social'
                  AND year(created_at) = 2026 AND month(created_at) = {month})
             / (SELECT sum(visits) FROM fct_visits WHERE channel = 'social'
                  AND year(visit_date) = 2026 AND month(visit_date) = {month})""")
    got = answers().get(field)
    if not isinstance(got, (int, float)) or abs(got - want) > 0.0002:
        pytest.fail(f"`{field}` must be paid bookings / visits for your channel, as a share with four decimals.")
```
**Hints.** 1. Work out the change in percent for each branch: (February - January) / January. One of them stands out. 2. In a query with two `WITH` steps, add `channel` to both steps and to the join. 3. The branch is `conversion`. By channel, direct, partner and search barely move. Social goes from 0.0326 to less than half of that. Compute the February value yourself.

### `guardrails` — lesson — Input metrics, output metrics and guardrails

**Goal.** Choose a small set of metrics that cannot all be gamed at once.
**Outline.** 1. *Output metrics* tell you the result (revenue). They move late. 2. *Input metrics* are things a team can change this week (visits, conversion). 3. *Guardrails* are metrics that must not get worse while you push another one. More bookings with more cancellations is not a win. 4. *Choosing*: one output, two or three inputs, one or two guardrails. 5. *Denominators*: a cancellation rate divides by all bookings, including pending ones. Say so in the definition.
**Diagram.** A scale with "bookings" pushed up on one side and "cancellation rate" as a rail under it that it must not cross.
**Worked example.** March 2026: 248 cancelled out of 3,437 bookings is 7.2%. Dividing by paid bookings instead gives 8.9%.

### `cancellation_rate` — exercise — A guardrail metric

**Goal.** Compute a guardrail with the right denominator and flag the months that break it. **Lesson page.** `guardrails`. **File.** `exercises/stage3/cancellation_rate.sql`

```sql scaffold
-- Cancellation rate = cancelled bookings / all bookings (paid, pending and cancelled).
-- The team's limit is 8%.
--
-- Return one row for each month in the data (15 rows), with the columns:
--   month, bookings, cancelled, cancellation_rate (a share, such as 0.0722),
--   over_limit (true when the rate is above 0.08)
--
-- Run it:  python run_sql.py exercises/stage3/cancellation_rate.sql
-- Check it: save, then press v in the course tab.

SELECT
    date_trunc('month', created_at) AS month,
    count(*) AS bookings
    -- TODO: cancelled, cancellation_rate, over_limit
FROM fct_bookings
WHERE status = 'paid'  -- TODO: is this the right set of bookings?
GROUP BY month;
```
```sql solution
SELECT
    date_trunc('month', created_at) AS month,
    count(*) AS bookings,
    count(*) FILTER (WHERE status = 'cancelled') AS cancelled,
    count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate,
    count(*) FILTER (WHERE status = 'cancelled') / count(*) > 0.08 AS over_limit
FROM fct_bookings
GROUP BY month;
```
**Check.** 15 rows; the rate may be rounded to four decimals; `over_limit` must be a boolean. Rounding the rate to two decimals before comparing gives wrong flags. The untouched file misses three columns.
```sql wrong
SELECT date_trunc('month', created_at) AS month, count(*) AS bookings,
       count(*) FILTER (WHERE status = 'cancelled') AS cancelled,
       cancelled / count(*) FILTER (WHERE status = 'paid') AS cancellation_rate,
       cancellation_rate > 0.08 AS over_limit
FROM fct_bookings GROUP BY month;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_cancellation_rate(kind):
    check_sql("exercises/stage3/cancellation_rate.sql", """
        SELECT date_trunc('month', created_at) AS month, count(*) AS bookings,
               sum((status = 'cancelled')::INT) AS cancelled,
               avg((status = 'cancelled')::INT) AS cancellation_rate,
               avg((status = 'cancelled')::INT) > 0.08 AS over_limit
        FROM fct_bookings GROUP BY month""", kind)
```
**Hints.** 1. The rate needs every booking in the denominator, so the `WHERE` has to go. 2. Count the cancelled ones with `count(*) FILTER (WHERE status = 'cancelled')`. 3. Divide that by `count(*)` for the rate, and add `> 0.08 AS over_limit` to the same division for the flag.

**Quiz topics.** Why the parts must multiply back; relative against absolute change; which branch to follow; what a tree cannot tell you; input against output metrics; what a guardrail is; choosing a denominator; splitting a branch by a dimension.

## Stage 4 — Choose the chart

### `question_to_chart` — lesson — From question to chart

**Goal.** Pick a chart from the question, not from the menu.
**Outline.** 1. *Say the question first.* 2. *A table of six questions*: change over time: line; compare categories: bar; parts of a total across a few periods: stacked bar; relation between two numbers: scatter; how values are spread: histogram; one value now: a single number. 3. *Altair in one paragraph*: data, a mark, and encodings that connect columns to x, y and color. Types: `:T` time, `:Q` number, `:N` name. 4. *A chart needs words*: a title that says what the reader sees, and axis titles with units. 5. *Pies*: people compare lengths better than angles. Use a bar when there are more than two or three parts.
**Diagram.** Six small sketches of the charts, each with its question under it.
**Worked example.** A complete Altair bar chart of paid bookings by channel for March 2026 (search 1,143, social 719, direct 660, partner 257), with each line explained.

### `pick_the_chart` — exercise — Match questions to charts

**Goal.** Choose a chart type for six real requests. **Lesson page.** `question_to_chart`. **File.** `exercises/stage4/pick_the_chart.yml`

```yaml scaffold
# Write one chart type for each request. Use each type once:
#   line, bar, stacked bar, scatter, histogram, single number
#
# Check it: save the file, then press v in the course tab.

# Linh: "What is our paid revenue this month?"
revenue_this_month: TODO

# An: "How did paid revenue change each month since January 2025?"
revenue_by_month: TODO

# Bao: "Which of our six cities earned the most in March?"
revenue_by_city: TODO

# Hoa: "In each of the last three months, how was the total split between the four channels?"
channel_share_by_month: TODO

# Tuan: "Do listings with a higher price per night get fewer bookings?"
price_and_bookings: TODO

# An: "Are most bookings small, with a few very large ones?"
booking_amounts: TODO
```
```yaml solution
revenue_this_month: single number
revenue_by_month: line
revenue_by_city: bar
channel_share_by_month: stacked bar
price_and_bookings: scatter
booking_amounts: histogram
```
**Check.** Each answer must equal the one listed. "Use each type once" removes the doubtful cases. Case and extra spaces do not matter. The untouched file fails on every line.
```yaml wrong
revenue_this_month: single number
revenue_by_month: bar
revenue_by_city: line
channel_share_by_month: stacked bar
price_and_bookings: scatter
booking_amounts: histogram
```
```python test
import pytest

from verifier.checks import load_yaml

ANSWERS = {
    "revenue_this_month": ("single number", "One value needs no axes."),
    "revenue_by_month": ("line", "This asks about change over time."),
    "revenue_by_city": ("bar", "This compares categories."),
    "channel_share_by_month": ("stacked bar", "This asks for the parts of a total in a few periods."),
    "price_and_bookings": ("scatter", "This asks how two numbers relate."),
    "booking_amounts": ("histogram", "This asks how values are spread."),
}


@pytest.mark.parametrize("request_name", ANSWERS)
def test_choice(request_name):
    got = " ".join(str(load_yaml("exercises/stage4/pick_the_chart.yml").get(request_name)).lower().split())
    want, clue = ANSWERS[request_name]
    if got != want:
        pytest.fail(f"{request_name}: {clue}")
```
**Hints.** 1. Look for the clue in each request: "each month since", "which of our", "split between", "higher ... fewer", "most ... a few". 2. Time goes with a line, ranking with a bar, two numbers with a scatter, spread with a histogram. 3. In order: single number, line, bar, stacked bar, scatter. The one left over is for the booking amounts.

### `revenue_trend` — exercise — Draw a trend

**Goal.** Turn a wrong bar chart of text labels into a line on a time axis. **Lesson page.** `question_to_chart`. **File.** `exercises/stage4/revenue_trend.py`

```python scaffold
"""Draw paid revenue by month as a trend.

Run it: streamlit run exercises/stage4/revenue_trend.py
Change the chart, not the query:
1. Use a line (mark_line) instead of bars.
2. Put month on x as a time field (type T), not as names (type N).
3. Give the y axis a title that includes the unit: Paid revenue (USD).
4. Give the chart a title that says what the reader sees.
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
        FROM fct_bookings
        WHERE status = 'paid'
        GROUP BY month
        ORDER BY month
    """).df()

chart = (
    alt.Chart(monthly, title="TODO")
    .mark_bar()
    .encode(
        x=alt.X("month:N"),
        y=alt.Y("revenue:Q"),
    )
)
st.altair_chart(chart)
```
```python solution
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
        FROM fct_bookings
        WHERE status = 'paid'
        GROUP BY month
        ORDER BY month
    """).df()

chart = (
    alt.Chart(monthly, title="Paid revenue grew through 2025 and dipped in February 2026")
    .mark_line(point=True)
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
    )
)
st.altair_chart(chart)
```
**Check.** The verifier reads the Vega-Lite specification that Streamlit sends to the browser: mark `line`, x `month` temporal, y `revenue` quantitative with a title (on the encoding or its axis) that contains `USD`, a chart title without `TODO`, and 15 rows of data. The untouched file has the wrong mark, type and titles.
```python test
import pytest

from verifier.checks import has_text, mark, one_chart, run_app

APP = "exercises/stage4/revenue_trend.py"


def test_line_over_time():
    spec, data = one_chart(run_app(APP))
    if mark(spec) != "line":
        pytest.fail(f"Use mark_line for a trend. The chart uses {mark(spec)}.")
    x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
    if (x.get("field"), x.get("type")) != ("month", "temporal"):
        pytest.fail('Put the time field on x: alt.X("month:T").')
    if (y.get("field"), y.get("type")) != ("revenue", "quantitative"):
        pytest.fail('Put the number on y: alt.Y("revenue:Q").')
    if len(data) != 15:
        pytest.fail(f"The chart must show all 15 months. It has {len(data)} rows.")


def test_titles():
    spec, _ = one_chart(run_app(APP))
    if not has_text(spec.get("title")):
        pytest.fail("Write a chart title that says what the reader sees.")
    y = spec["encoding"].get("y", {})
    if "USD" not in str(y.get("title") or (y.get("axis") or {}).get("title")):
        pytest.fail('Give the y axis a title with the unit: title="Paid revenue (USD)".')
```
**Hints.** 1. All four changes are inside the `chart = (...)` block. 2. The letter after the colon is the type: `month:N` treats dates as names, `month:T` treats them as time. `alt.Y` takes a `title`. 3. `.mark_line()`, `x=alt.X("month:T")`, `y=alt.Y("revenue:Q", title="Paid revenue (USD)")`, and your own sentence in `title=`.

### `honest_axes` — lesson — Honest axes and quiet colors

**Goal.** Spot and fix the choices that make a correct number mislead.
**Outline.** 1. *Bars start at zero.* The length is the value, so a cut axis changes the message. A line may start elsewhere, because the reader looks at the slope. 2. *Sort bars by value*, not by the alphabet, unless the order has a meaning (months, age groups). 3. *Horizontal bars* leave room for long names. 4. *One color for one message*: gray for the background, one strong color for the thing you talk about. 5. *Color blindness*: do not rely on red against green alone. 6. *Two y axes* let you make any two lines cross. Use two charts.
**Diagram.** The same six city bars twice: on the left the axis starts at 15,000 in alphabetical order; on the right it starts at zero, sorted.
**Worked example.** March revenue for Hanoi (394,020) and Da Nang (316,520). Hanoi is 1.24 times Da Nang. With an axis that starts at 300,000 the Hanoi bar looks 5.7 times as long.

### `ranked_bars` — exercise — Fix a misleading bar chart

**Goal.** Repair a cut axis and a meaningless order. **Lesson page.** `honest_axes`. **File.** `exercises/stage4/ranked_bars.py`

```python scaffold
"""Fix a bar chart that misleads.

Run it: streamlit run exercises/stage4/ranked_bars.py
Bao says: "Hanoi earns 60 times what Hue earns!" It earns about 19 times that. The chart is wrong in three ways:
1. The revenue axis does not start at zero.
2. The cities are in alphabetical order. Sort them by revenue, largest first.
3. The bars are vertical. Put city on y and revenue on x, so the names are easy to read.
The query is correct. Do not change it.
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    by_city = con.execute("""
        SELECT city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY city
    """).df()

chart = (
    alt.Chart(by_city, title="Paid revenue by city, March 2026")
    .mark_bar(clip=True)
    .encode(
        x=alt.X("city:N", title=None),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)", scale=alt.Scale(domain=[15_000, 400_000])),
    )
)
st.altair_chart(chart)
```
```python solution
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    by_city = con.execute("""
        SELECT city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY city
    """).df()

chart = (
    alt.Chart(by_city, title="Paid revenue by city, March 2026")
    .mark_bar()
    .encode(
        x=alt.X("revenue:Q", title="Paid revenue (USD)"),
        y=alt.Y("city:N", title=None, sort="-x"),
    )
)
st.altair_chart(chart)
```
**Check.** Mark `bar`; `city` on y; `revenue` on x; no `zero=False` and no domain that starts above 0; the sort on y is `"-x"` (also accepted: `alt.EncodingSortField` on `revenue` or `alt.SortByEncoding` on `x`, descending, an explicit list of cities in the right order, or `None` with ranked rows). The untouched file fails all three.
```python wrong
import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    by_city = con.execute("""
        SELECT city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
        GROUP BY city ORDER BY revenue DESC
    """).df()
st.altair_chart(alt.Chart(by_city).mark_bar().encode(x="revenue:Q", y="city:N"))
```
```python test
import pytest

from verifier.checks import KINDS, largest_first, mark, one_chart, run_app, zero_based

APP = "exercises/stage4/ranked_bars.py"


def bars(kind="course"):
    spec, data = one_chart(run_app(APP, kind))
    if mark(spec) != "bar":
        pytest.fail("Keep mark_bar. This chart compares categories.")
    x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
    if (x.get("field"), x.get("type"), y.get("field")) != ("revenue", "quantitative", "city"):
        pytest.fail("Put revenue on x and city on y.")
    return x, y, data


def test_bars_start_at_zero():
    x, _, _ = bars()
    if not zero_based(x):
        pytest.fail("Bars must start at zero. Remove the scale from the revenue axis.")


@pytest.mark.parametrize("kind", KINDS)
def test_largest_city_first(kind):
    _, y, data = bars(kind)
    if not largest_first(y, data):
        pytest.fail('Sort the cities by revenue, largest first: alt.Y("city:N", sort="-x"). '
                    "By default Altair sorts names by the alphabet.")
```
**Hints.** 1. Swap the two encodings first, then look at the scale, then at the order. 2. Without a `scale`, Altair starts bars at zero. An `ORDER BY` in the query does not help: Altair sorts names itself unless you pass `sort`. 3. `x=alt.X("revenue:Q", title="Paid revenue (USD)"),` and `y=alt.Y("city:N", title=None, sort="-x")`

### `highlight_one` — exercise — Make one line stand out

**Goal.** Use color for the message and gray for the rest. **Lesson page.** `honest_axes`. **File.** `exercises/stage4/highlight_one.py`

```python scaffold
"""Six lines in six colors: nobody can find Da Nang.

Run it: streamlit run exercises/stage4/highlight_one.py
Linh wants to see how Da Nang does against the other cities.
1. Keep one line for each city, but draw the other five in lightgray.
2. Give Da Nang one strong color.
With a fixed color, Altair no longer knows where one city ends and the next begins,
so tell it with detail="city:N".
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid'
        GROUP BY month, city
        ORDER BY month, city
    """).df()

chart = (
    alt.Chart(monthly, title="Paid revenue: Da Nang and the other cities")
    .mark_line()
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
        color=alt.Color("city:N"),  # TODO: a condition instead of six colors
    )
)
st.altair_chart(chart)
```
```python solution
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")

with duckdb.connect(DB, read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, city, sum(amount) AS revenue
        FROM fct_bookings
        JOIN dim_listings USING (listing_id)
        WHERE status = 'paid'
        GROUP BY month, city
        ORDER BY month, city
    """).df()

chart = (
    alt.Chart(monthly, title="Paid revenue: Da Nang and the other cities")
    .mark_line()
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("revenue:Q", title="Paid revenue (USD)"),
        detail="city:N",
        color=alt.when(alt.datum.city == "Da Nang").then(alt.value("#6d28d9")).otherwise(alt.value("lightgray")),
    )
)
st.altair_chart(chart)
```
**Check.** Mark `line`; `detail` is `city`; `color` has a condition whose test names `Da Nang` with one value, and another value `lightgray` for the rest. The reversed test (`!=`, with the two colors swapped) passes too; `!=` without the swap fails. `alt.condition(...)` produces the same specification and also passes. The untouched file colors by `city` and fails. Leaving out `detail` joins all cities into one zigzag line and fails.
```python wrong
import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    monthly = con.execute("""
        SELECT date_trunc('month', created_at) AS month, city, sum(amount) AS revenue
        FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid' GROUP BY month, city
    """).df()
st.altair_chart(alt.Chart(monthly).mark_line().encode(
    x="month:T", y="revenue:Q",
    color=alt.condition(alt.datum.city == "Da Nang", alt.value("#6d28d9"), alt.value("lightgray")),
))
```
```python test
import pytest

from verifier.checks import mark, one_chart, run_app

APP = "exercises/stage4/highlight_one.py"


def encoding():
    spec, _ = one_chart(run_app(APP))
    if mark(spec) != "line":
        pytest.fail("Keep mark_line. This chart shows change over time.")
    return spec["encoding"]


def test_one_line_for_each_city():
    detail = encoding().get("detail") or {}
    if "city" not in [d.get("field") for d in (detail if isinstance(detail, list) else [detail])]:
        pytest.fail('Add detail="city:N", or Altair joins all cities into one line.')


def test_only_da_nang_has_a_color():
    color = encoding().get("color") or {}
    condition = color.get("condition") or {}
    condition = condition[0] if isinstance(condition, list) else condition
    test = str(condition.get("test"))
    if "Da Nang" not in test or not condition.get("value") or not color.get("value"):
        pytest.fail("Give Da Nang its own color with alt.when(alt.datum.city == \"Da Nang\").")
    da_nang, others = condition["value"], color["value"]
    if (test.count("!") + test.count("'not'")) % 2:  # the test picks the other cities
        da_nang, others = others, da_nang
    gray = ("lightgray", "lightgrey", "#d3d3d3")
    if others.lower() not in gray or da_nang.lower() in gray:
        pytest.fail("Draw the other five cities in lightgray, and Da Nang in one strong color.")
```
**Hints.** 1. Color now answers one question: is this Da Nang or not? 2. `alt.when(test).then(alt.value("...")).otherwise(alt.value("..."))` picks one of two fixed colors. The test compares `alt.datum.city` with a name. 3. `detail="city:N", color=alt.when(alt.datum.city == "Da Nang").then(alt.value("#6d28d9")).otherwise(alt.value("lightgray"))`

**Quiz topics.** Chart for a trend; chart for a ranking; why bars start at zero; when a line may not; the Altair types `:T`, `:Q`, `:N`; why `ORDER BY` does not sort Altair bars; one color for one message; the problem with two y axes.

## Stage 5 — A Streamlit app on DuckDB

### `how_streamlit_runs` — lesson — How Streamlit runs your script

**Goal.** Predict what happens when a user touches a widget.
**Outline.** 1. *A script, not a server program*: Streamlit runs the file from top to bottom and draws each call. 2. *Reruns*: each widget change runs the whole file again. The widget call returns the new value. 3. *The pieces*: `st.title`, `st.metric`, `st.dataframe`, `st.altair_chart`. 4. *Opening DuckDB*: `duckdb.connect(path, read_only=True)` inside `with`, so the connection closes after each query. A DuckDB file accepts one writing process, or several reading ones. An open writer makes the app fail with `Could not set lock on file`. 5. *The `query()` helper* used in all later apps, line by line. `HOMESTAY_DB` lets the checker point the app at another copy of the data.
**Diagram.** A loop: script runs top to bottom, page appears, user picks a city, script runs again. The changed value is marked.
**Worked example.** The `query()` helper with a five-line app that shows the number of paid bookings (34,118).

### `first_app` — exercise — A title, a number and a table

**Goal.** Build a small app from a question. **Lesson page.** `how_streamlit_runs`. **File.** `exercises/stage5/first_app.py`

```python scaffold
"""A first dashboard for Linh: March 2026.

Run it: streamlit run exercises/stage5/first_app.py
1. Title: Homestay revenue
2. A metric with the label "Paid revenue" that shows March 2026 paid revenue, such as $1,200,000.
3. A table (st.dataframe) with one row for each city and the columns city and revenue,
   largest revenue first.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'  -- TODO: the paid rule
    GROUP BY city
""")

# TODO: title, metric and table. The total is by_city["revenue"].sum().
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    GROUP BY city
    ORDER BY revenue DESC
""")

st.title("Homestay revenue")
st.metric("Paid revenue", f"${by_city['revenue'].sum():,.0f}")
st.dataframe(by_city, hide_index=True)
```
**Check.** Title text, the metric on both datasets (within 0.5%, so `$1.20M` passes), and one table with six rows sorted by revenue whose sum equals the metric. The untouched file draws nothing.
```python test
import pytest

from verifier.checks import KINDS, check_metric, run_app, scalar

APP = "exercises/stage5/first_app.py"
MARCH = "SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"


def test_title():
    if [t.value.strip() for t in run_app(APP).title] != ["Homestay revenue"]:
        pytest.fail('Add st.title("Homestay revenue").')


@pytest.mark.parametrize("kind", KINDS)
def test_paid_revenue(kind):
    check_metric(run_app(APP, kind), "Paid revenue", scalar(MARCH, kind), kind)


@pytest.mark.parametrize("kind", KINDS)
def test_table(kind):
    tables = run_app(APP, kind).dataframe
    if len(tables) != 1 or not {"city", "revenue"} <= set(tables[0].value.columns):
        pytest.fail("Show one st.dataframe with the columns city and revenue.")
    revenue = tables[0].value["revenue"].tolist()
    if len(revenue) != 6 or abs(sum(revenue) - scalar(MARCH, kind)) > 1:
        pytest.fail("The table must have six cities whose revenue adds up to the metric.")
    if revenue != sorted(revenue, reverse=True):
        pytest.fail("Sort the table by revenue, largest first.")
```
**Hints.** 1. Fix the query first (paid only, sorted), then add three `st.` calls below it. 2. `ORDER BY revenue DESC` sorts the table. `f"${total:,.0f}"` turns 1200000.0 into `$1,200,000`. 3. `st.title("Homestay revenue")`, `st.metric("Paid revenue", f"${by_city['revenue'].sum():,.0f}")`, `st.dataframe(by_city, hide_index=True)`

### `filters_and_parameters` — lesson — Filters that reach the query

**Goal.** Connect widgets to SQL safely and handle the odd cases.
**Outline.** 1. *A widget returns a value*: `city = st.selectbox("City", options, key="city")`. The `key` is a stable name for the widget. 2. *Options come from the data*, not from a typed list. 3. *Parameters*: pass values with `?` and a list. Never build SQL from widget text: a quote in a name breaks it, and an attacker can change the query. 4. *An "All cities" choice*: `(? = 'All cities' OR city = ?)` with the value given twice. 5. *A date range* from `st.date_input` is a tuple. It holds only one date while the user is still choosing, so check its length and call `st.stop()`. 6. *No rows*: `sum()` over nothing is `NULL`. In a DataFrame it becomes `nan`, and the page shows `$nan`. Say "No paid bookings" instead.
**Diagram.** A selectbox value travelling into the `?` of a query, and the result travelling back to a metric.
**Worked example.** A channel filter with one parameter, paid bookings for `social` in March 2026 (719).

### `city_filter` — exercise — Filter by city

**Goal.** Wire a selectbox into a parameterized query. **Lesson page.** `filters_and_parameters`. **File.** `exercises/stage5/city_filter.py`

```python scaffold
"""Let the reader choose a city.

Run it: streamlit run exercises/stage5/city_filter.py
1. Add a selectbox with the label City and key="city".
   Options: "All cities" first, then every city from the database in alphabetical order.
2. Make the metric follow the choice. Pass the city as a query parameter (?), not with an f-string.
The metric shows paid revenue for March 2026.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid revenue, March 2026")

cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
# TODO: city = st.selectbox(...)

result = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      -- TODO: the city rule
""")
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid revenue, March 2026")

cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")

result = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
```
**Check.** AppTest finds the selectbox by key, compares its options with the database, then selects All cities, Hanoi and Hue and checks the metric each time, on both datasets. A second test adds a listing in a made-up city named `Vung Tau's Coast` to a copy of the data: an f-string query breaks on the quote and a typed list of cities misses it. The untouched file has no selectbox.
```python wrong
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
rule = "" if city == "All cities" else f"AND city = '{city}'"
result = query(f"""
    SELECT sum(amount) AS revenue FROM fct_bookings JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31' {rule}
""")
st.metric("Paid revenue", f"${result['revenue'][0]:,.0f}")
```
```python test
import shutil

import duckdb
import pytest

from verifier.checks import KINDS, check_metric, db, no_error, run_app, scalar, widget

APP = "exercises/stage5/city_filter.py"
MARCH = """SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
           WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"""


def test_options():
    names = ["Da Lat", "Da Nang", "Hanoi", "Ho Chi Minh City", "Hoi An", "Hue"]
    if list(widget(run_app(APP), "selectbox", "city").options) != ["All cities", *names]:
        pytest.fail("The options must be All cities, then every city in alphabetical order.")


@pytest.mark.parametrize("kind", KINDS)
def test_metric_follows_the_city(kind):
    at = run_app(APP, kind)
    check_metric(at, "Paid revenue", scalar(MARCH, kind), kind)
    for city in ("Hanoi", "Hue"):
        no_error(widget(at, "selectbox", "city").select(city).run())
        check_metric(at, "Paid revenue", scalar(f"{MARCH} AND city = '{city}'", kind), kind)


def test_a_new_city_with_a_quote(tmp_path):
    name = "Vung Tau's Coast"
    copy = shutil.copy(db(), tmp_path / "new_city.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("UPDATE dim_listings SET city = ? WHERE city = 'Hue'", [name])
    at = run_app(APP, HOMESTAY_DB=str(copy))
    box = widget(at, "selectbox", "city")
    if name not in box.options:
        pytest.fail("Read the cities from the database, so that a new city appears by itself.")
    if box.select(name).run().exception:
        pytest.fail("A city name with a quote breaks the query. Pass the city as a parameter (?).")
    check_metric(at, "Paid revenue", scalar(f"{MARCH} AND city = 'Hue'"))
```
**Hints.** 1. `st.selectbox` returns the chosen text. Store it in `city` before the query runs. 2. Put `["All cities", *cities]` in the options. In the SQL, `(? = 'All cities' OR city = ?)` lets everything through for the first choice. 3. Add that rule after `AND`, and pass the values as the second argument: `query("...", [city, city])`.

### `date_filter` — exercise — A date range that never breaks

**Goal.** Handle a half-chosen range and an empty result. **Lesson page.** `filters_and_parameters`. **File.** `exercises/stage5/date_filter.py`

```python scaffold
"""Paid revenue in Hue for any date range.

Run it: streamlit run exercises/stage5/date_filter.py
It works until you click. Try it: pick only a start date. Then pick 2026-03-05 as both the start and
the end: nobody booked in Hue that day. Fix both cases:
1. While only one date is chosen, show st.info("Choose a start and an end date.") and stop.
2. When there are no paid bookings, show st.info("No paid bookings in this period.") and no metric.
Both the start and the end date are included in the total.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Hue")

limits = query("SELECT min(created_at) AS first, max(created_at) AS last FROM fct_bookings")
first, last = limits["first"][0].date(), limits["last"][0].date()
dates = st.date_input("Booked between", (first, last), min_value=first, max_value=last, key="dates")

start, end = dates  # TODO: this fails when `dates` holds one date

revenue = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue' AND created_at BETWEEN ? AND ?
""", [start, end])["revenue"][0]

st.metric("Paid revenue", f"${revenue:,.0f}")  # TODO: no metric when there is nothing to show
```
```python solution
import os

import duckdb
import pandas as pd
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Hue")

limits = query("SELECT min(created_at) AS first, max(created_at) AS last FROM fct_bookings")
first, last = limits["first"][0].date(), limits["last"][0].date()
dates = st.date_input("Booked between", (first, last), min_value=first, max_value=last, key="dates")

if len(dates) != 2:
    st.info("Choose a start and an end date.")
    st.stop()
start, end = dates

revenue = query("""
    SELECT sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND city = 'Hue' AND created_at BETWEEN ? AND ?
""", [start, end])["revenue"][0]

if pd.isna(revenue):
    st.info("No paid bookings in this period.")
else:
    st.metric("Paid revenue", f"${revenue:,.0f}")
```
**Check.** AppTest checks the full range, March 2026, one chosen date (one `st.info`, no metric, no error) and a day without paid bookings in Hue that the test finds in the data (one `st.info`, no metric). The untouched file raises `ValueError: not enough values to unpack` for one date and shows `$nan` for the empty day.
```python test
from datetime import date

import pytest

from verifier.checks import KINDS, check_metric, no_error, run_app, scalar, widget

APP = "exercises/stage5/date_filter.py"
HUE = """SELECT sum(amount) FROM fct_bookings JOIN dim_listings USING (listing_id)
         WHERE status = 'paid' AND city = 'Hue'"""


def only_a_note(at, words):
    if len(at.metric) or [words in i.value for i in at.info] != [True]:
        shown = f"a metric that shows {at.metric[0].value}" if len(at.metric) else f"{len(at.info)} st.info messages"
        pytest.fail(f'Show only st.info("{words} ...") in this case. The app shows {shown}.')


@pytest.mark.parametrize("kind", KINDS)
def test_ranges(kind):
    at = run_app(APP, kind)
    check_metric(at, "Paid revenue", scalar(HUE, kind), kind)
    no_error(widget(at, "date_input", "dates").set_value((date(2026, 3, 1), date(2026, 3, 31))).run())
    check_metric(at, "Paid revenue", scalar(f"{HUE} AND created_at BETWEEN '2026-03-01' AND '2026-03-31'", kind), kind)


def test_one_date_chosen():
    at = run_app(APP)
    only_a_note(no_error(widget(at, "date_input", "dates").set_value((date(2026, 3, 1),)).run()), "Choose a start")


@pytest.mark.parametrize("kind", KINDS)
def test_day_without_bookings(kind):
    quiet = scalar("""SELECT min(visit_date) FROM fct_visits WHERE visit_date NOT IN (
        SELECT created_at FROM fct_bookings JOIN dim_listings USING (listing_id)
        WHERE status = 'paid' AND city = 'Hue')""", kind)
    at = run_app(APP, kind)
    only_a_note(no_error(widget(at, "date_input", "dates").set_value((quiet, quiet)).run()), "No paid bookings")
```
**Hints.** 1. `dates` is a tuple. Look at its length before you unpack it. 2. `st.stop()` ends the run at that line, so nothing below it is drawn. An empty sum arrives as `nan`; `pd.isna(revenue)` is true for it. 3. `if len(dates) != 2:` then `st.info("Choose a start and an end date.")` and `st.stop()`. Later, `if pd.isna(revenue): st.info("No paid bookings in this period.")` with the metric under `else:`. Import pandas as `pd`.

### `caching` — lesson — Cache the queries

**Goal.** Know what a cache saves, when it goes stale, and where it is shared.
**Outline.** 1. *The cost of reruns*: every click runs every query again. On a cloud warehouse each one costs money. 2. *`@st.cache_data`* stores a function's result for its arguments. The same arguments give the stored result. 3. *`ttl`* (time to live) sets how many seconds a result stays valid. Without it, yesterday's numbers can stay on screen until the app restarts. Choose it from how often the data loads. 4. *All users share the cache.* Never cache a result that only one user may see without the user in the arguments. 5. *`@st.cache_resource`* is for one shared object, such as a connection to a server. This course opens DuckDB for each query, so it does not need it. 6. *Clear it*: press `C` in the browser, then click **Clear caches**, or call `st.cache_data.clear()`.
**Diagram.** Two reruns: the first goes through to DuckDB, the second stops at a box labelled cache. A small clock on the box says `ttl=600`.
**Worked example.** `load_revenue(city)` with a printed line inside it: the line appears in the terminal once for each city, not once for each click.

### `cache_queries` — exercise — Stop asking twice

**Goal.** Cache a query function with a time limit. **Lesson page.** `caching`. **File.** `exercises/stage5/cache_queries.py`

```python scaffold
"""Every click runs every query again. Fix that.

Run it: streamlit run exercises/stage5/cache_queries.py
Watch the terminal while you change the city back and forth. Each line is one query.
1. Cache the `query` function with st.cache_data.
2. Give the cache a time limit of 10 minutes (ttl), so that new data still arrives.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


# TODO: cache this function
def query(sql, params=None):
    print("query sent to DuckDB")
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid bookings, March 2026")
cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
result = query("""
    SELECT count(*) AS bookings
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid bookings", f"{result['bookings'][0]:,.0f}")
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    print("query sent to DuckDB")
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


st.title("Paid bookings, March 2026")
cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
result = query("""
    SELECT count(*) AS bookings
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid'
      AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid bookings", f"{result['bookings'][0]:,.0f}")
```
**Check.** The test replaces `duckdb.connect` with a version that counts calls. It opens the app, selects Hanoi, then goes back to All cities: that last step must open no connection, and the metric must be right each time. A second test reads the resolved `ttl` from Streamlit's cache registry and wants 600 seconds, however it is written. Time is never measured. The untouched file opens two connections on every click.
```python wrong
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")
result = query("""
    SELECT count(*) AS bookings FROM fct_bookings JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
      AND (? = 'All cities' OR city = ?)
""", [city, city])
st.metric("Paid bookings", f"{result['bookings'][0]:,.0f}")
```
```python test
import duckdb
import pytest
from streamlit.runtime.caching.cache_data_api import _data_caches

from verifier.checks import check_metric, no_error, run_app, scalar, widget

APP = "exercises/stage5/cache_queries.py"
MARCH = """SELECT count(*) FROM fct_bookings JOIN dim_listings USING (listing_id)
           WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"""


def test_same_question_is_not_asked_twice(monkeypatch):
    all_cities, hanoi = scalar(MARCH), scalar(f"{MARCH} AND city = 'Hanoi'")
    calls, connect = [], duckdb.connect
    monkeypatch.setattr(duckdb, "connect", lambda *a, **k: calls.append(1) or connect(*a, **k))
    at = run_app(APP)
    check_metric(at, "Paid bookings", all_cities)
    no_error(widget(at, "selectbox", "city").select("Hanoi").run())
    check_metric(at, "Paid bookings", hanoi)
    calls.clear()
    no_error(widget(at, "selectbox", "city").select("All cities").run())
    check_metric(at, "Paid bookings", all_cities)
    if calls:
        pytest.fail(f"Going back to All cities sent {len(calls)} more queries. Put @st.cache_data above `query`.")


def test_ten_minute_limit():
    run_app(APP)
    limits = {cache.fresh_ttl_seconds for caches in _data_caches._function_caches.values() for cache in caches.values()}
    if limits != {600}:
        pytest.fail("Give the cache a limit of 10 minutes: @st.cache_data(ttl=600).")
```
**Hints.** 1. One decorator above `def query` is enough. Nothing else in the file has to change. 2. A decorator is a line that starts with `@`. `st.cache_data` takes `ttl` in seconds. 3. `@st.cache_data(ttl=600)`

**Quiz topics.** What a rerun runs; what `read_only=True` allows; why query parameters; what `st.date_input` returns halfway; what an empty `sum()` becomes; what `st.cache_data` uses as its key; what `ttl` does; who shares the cache.

## Stage 6 — KPI row and layout

### `page_order` — lesson — Lay out the page

**Goal.** Put things in the order a reader needs them, and give each number a comparison.
**Outline.** 1. *Top to bottom*: the KPI row (three to five key numbers), then the trend, then the breakdown, then detail rows. 2. *KPI row in Streamlit*: `st.columns(3)`, then `column.metric(...)`. 3. *Number format*: `$1,200,000`, `2,779`, `$432`. Round to what the reader can use. 4. *A delta*: `st.metric(label, value, delta)`. Streamlit colors a delta that starts with `-` red and any other green. A zero delta is gray with no arrow. `delta_color="inverse"` swaps the colors for metrics where up is bad. 5. *Percent or percentage points*: a rate that goes from 8.75% to 7.22% fell by 1.5 percentage points. 6. *One page, one filter set*: every part must answer to the same filter and the same definition.
**Diagram.** A page wireframe with four bands: KPI row, trend, breakdown, detail, and an arrow for the reading order.
**Worked example.** A two-column row for January 2026 with revenue `$1,333,160` and paid bookings `2,947`.

### `kpi_row` — exercise — Build a KPI row

**Goal.** Show three formatted numbers side by side. **Lesson page.** `page_order`. **File.** `exercises/stage6/kpi_row.py`

```python scaffold
"""Build the KPI row for March 2026.

Run it: streamlit run exercises/stage6/kpi_row.py
Show three metrics side by side, in this order:
   Paid revenue            for example $1,200,000
   Paid bookings           for example 2,779
   Average booking value   for example $432 (paid revenue / paid bookings)
Each metric goes in its own column of st.columns(3).
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


march = query("""
    SELECT sum(amount) AS revenue, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
""").iloc[0]

st.title("March 2026")
st.metric("Paid revenue", march["revenue"])  # TODO: columns, formats and the other two metrics
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


march = query("""
    SELECT sum(amount) AS revenue, count(*) AS bookings
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
""").iloc[0]

st.title("March 2026")
revenue, bookings, value = st.columns(3)
revenue.metric("Paid revenue", f"${march['revenue']:,.0f}")
bookings.metric("Paid bookings", f"{march['bookings']:,.0f}")
value.metric("Average booking value", f"${march['revenue'] / march['bookings']:,.0f}")
```
**Check.** Three columns, each with exactly one metric, in the given order. Values match on both datasets. The two money values start with `$`, and no value has more than two decimals. The untouched file has no columns.
```python test
import re

import pytest

from verifier.checks import KINDS, check_metric, run_app, scalar

APP = "exercises/stage6/kpi_row.py"
LABELS = ["Paid revenue", "Paid bookings", "Average booking value"]
MARCH = "FROM fct_bookings WHERE status = 'paid' AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"


def test_three_columns():
    found = [[m.label for m in column.metric] for column in run_app(APP).columns]
    if found != [[label] for label in LABELS]:
        pytest.fail(f"Use st.columns(3) with one metric in each, in this order: {', '.join(LABELS)}.")


@pytest.mark.parametrize("kind", KINDS)
def test_values(kind):
    at = run_app(APP, kind)
    for label, value in zip(LABELS, ("sum(amount)", "count(*)", "avg(amount)")):
        check_metric(at, label, scalar(f"SELECT {value} {MARCH}", kind), kind)


def test_formats():
    values = {m.label: m.value for m in run_app(APP).metric}
    for label in (LABELS[0], LABELS[2]):
        if not values.get(label, "").startswith("$"):
            pytest.fail(f"{label} is money. Start the value with $.")
    if any(re.search(r"\.\d{3}", v) or re.search(r"\d{5}", v) for v in values.values()):
        pytest.fail('Format the numbers: f"{x:,.0f}" adds commas and drops the decimals.')
```
**Hints.** 1. `st.columns(3)` returns three columns. Call `.metric` on each one instead of on `st`. 2. `revenue, bookings, value = st.columns(3)` names them. The third number is revenue divided by bookings. 3. `value.metric("Average booking value", f"${march['revenue'] / march['bookings']:,.0f}")`, and the other two in the same way.

### `kpi_delta` — exercise — Better or worse than last month?

**Goal.** Add a comparison whose color means the right thing. **Lesson page.** `page_order`. **File.** `exercises/stage6/kpi_delta.py`

```python scaffold
"""Compare March 2026 with February 2026.

Run it: streamlit run exercises/stage6/kpi_delta.py
1. Paid revenue: add a delta with the change in percent, one decimal and a sign, such as +17.6%.
2. Cancellation rate: add a delta in percentage points, such as -1.5 pp.
   Fewer cancellations are good, so the colors must be swapped for this metric.
"""

import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


months = query("""
    SELECT
        date_trunc('month', created_at) AS month,
        sum(amount) FILTER (WHERE status = 'paid') AS revenue,
        count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate
    FROM fct_bookings
    WHERE created_at >= DATE '2026-02-01'
    GROUP BY month
    ORDER BY month
""")
february, march = months.iloc[0], months.iloc[1]

left, right = st.columns(2)
left.metric("Paid revenue", f"${march['revenue']:,.0f}")  # TODO: delta
right.metric("Cancellation rate", f"{march['cancellation_rate']:.1%}")  # TODO: delta and its color
```
```python solution
import os

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


months = query("""
    SELECT
        date_trunc('month', created_at) AS month,
        sum(amount) FILTER (WHERE status = 'paid') AS revenue,
        count(*) FILTER (WHERE status = 'cancelled') / count(*) AS cancellation_rate
    FROM fct_bookings
    WHERE created_at >= DATE '2026-02-01'
    GROUP BY month
    ORDER BY month
""")
february, march = months.iloc[0], months.iloc[1]

left, right = st.columns(2)
growth = march["revenue"] / february["revenue"] - 1
left.metric("Paid revenue", f"${march['revenue']:,.0f}", f"{growth:+.1%}")
points = 100 * (march["cancellation_rate"] - february["cancellation_rate"])
right.metric("Cancellation rate", f"{march['cancellation_rate']:.1%}", f"{points:+.1f} pp", delta_color="inverse")
```
**Check.** On the course data the deltas are +17.6% (green) and -1.5 pp (green). On the second dataset revenue falls by 11.3%, so that delta must be negative and red. The test reads the color Streamlit computed, and wants a sign and the unit (`%` or `pp`). A copy with extra cancellations in March must turn the second delta red. The untouched file has no deltas.
```python wrong
import os

import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    months = con.execute("""
        SELECT date_trunc('month', created_at) AS month, sum(amount) FILTER (WHERE status = 'paid') AS revenue,
               count(*) FILTER (WHERE status = 'cancelled') / count(*) AS rate
        FROM fct_bookings WHERE created_at >= DATE '2026-02-01' GROUP BY month ORDER BY month
    """).df()
a, b = months.iloc[0], months.iloc[1]
st.metric("Paid revenue", f"${b['revenue']:,.0f}", f"{b['revenue'] / a['revenue'] - 1:+.1%}")
st.metric("Cancellation rate", f"{b['rate']:.1%}", f"{100 * (b['rate'] - a['rate']):+.1f} pp")
```
```python test
import shutil

import duckdb
import pytest
from streamlit.proto.Metric_pb2 import Metric

from verifier.checks import KINDS, db, metric, number, run_app, scalar

APP = "exercises/stage6/kpi_delta.py"


RATE = "100.0 * count(*) FILTER (WHERE status = 'cancelled') / count(*)"


def month(value, number_):
    return f"SELECT {value} FROM fct_bookings WHERE created_at >= '2026-01-01' AND month(created_at) = {number_}"


def check_delta(at, label, want, up_is_good, unit):
    element = metric(at, label)
    if not element.delta:
        pytest.fail(f"{label} has no delta. It is the third argument of st.metric.")
    if not element.delta.startswith(("+", "-")) or unit.strip() not in element.delta:
        pytest.fail(f"The delta of {label} is {element.delta}. Write it with a sign and the unit {unit}, such as {want:+.1f}{unit}.")
    if abs(number(element.delta) - want) > 0.051:
        pytest.fail(f"The delta of {label} is {element.delta}, expected {want:+.1f}.")
    good = (want > 0) == up_is_good
    if element.proto.color != (Metric.MetricColor.GREEN if good else Metric.MetricColor.RED):
        pytest.fail(f'{label} has the wrong delta color. Use delta_color="inverse" only where up is bad.')


@pytest.mark.parametrize("kind", KINDS)
def test_revenue_delta(kind):
    paid = "sum(amount) FILTER (WHERE status = 'paid')"
    want = 100 * (scalar(month(paid, 3), kind) / scalar(month(paid, 2), kind) - 1)
    check_delta(run_app(APP, kind), "Paid revenue", want, True, "%")


@pytest.mark.parametrize("kind", KINDS)
def test_cancellation_delta(kind):
    check_delta(run_app(APP, kind), "Cancellation rate", scalar(month(RATE, 3), kind) - scalar(month(RATE, 2), kind), False, " pp")


def test_more_cancellations_are_red(tmp_path):
    copy = shutil.copy(db(), tmp_path / "bad_march.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("UPDATE fct_bookings SET status = 'cancelled' WHERE created_at >= '2026-03-01' AND booking_id % 5 = 0")
        march, february = (con.execute(month(RATE, n)).fetchone()[0] for n in (3, 2))
    check_delta(run_app(APP, HOMESTAY_DB=str(copy)), "Cancellation rate", march - february, False, " pp")
```
**Hints.** 1. The delta is the third argument of `metric`, after the label and the value. It can be text. 2. In a format string `+` always writes the sign: `f"{growth:+.1%}"`. For points, multiply the difference of the two rates by 100. 3. `f"{points:+.1f} pp", delta_color="inverse"` as the last two arguments of the cancellation metric.

### `one_page` — exercise — A page that agrees with itself

**Goal.** Find a breakdown that does not add up to its KPI, and fix it. **Lesson page.** `page_order`. **File.** `exercises/stage6/one_page.py`

```python scaffold
"""A page whose parts disagree.

Run it: streamlit run exercises/stage6/one_page.py
Choose a month and add up the city bars. The total is not the same as the KPI.
1. Fix the city query: it must use the same definition and the same month as the KPI.
2. Put the parts in reading order: month filter, KPI, trend chart, city chart.
"""

import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


trend = query("""
    SELECT strftime(created_at, '%Y-%m') AS month, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY month
    ORDER BY month DESC
""")
month = st.selectbox("Month", trend["month"], key="month")

# TODO: this query ignores the chosen month and does not use the paid rule
by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status <> 'cancelled' AND created_at >= DATE '2026-03-01'
    GROUP BY city
""")

# TODO: the charts and the metric below are not in reading order
st.altair_chart(
    alt.Chart(by_city, title="Paid revenue by city")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="USD"), y=alt.Y("city:N", sort="-x", title=None))
)
# `month` is text here, such as 2026-03. The type O (ordinal) keeps such names in order.
st.altair_chart(
    alt.Chart(trend, title="Paid revenue by month")
    .mark_line(point=True)
    .encode(x=alt.X("month:O", title=None), y=alt.Y("revenue:Q", title="USD"))
)
revenue = trend.loc[trend["month"] == month, "revenue"].iloc[0]
st.metric("Paid revenue", f"${revenue:,.0f}")
```
```python solution
import os

import altair as alt
import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


trend = query("""
    SELECT strftime(created_at, '%Y-%m') AS month, sum(amount) AS revenue
    FROM fct_bookings
    WHERE status = 'paid'
    GROUP BY month
    ORDER BY month DESC
""")
month = st.selectbox("Month", trend["month"], key="month")

by_city = query("""
    SELECT city, sum(amount) AS revenue
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = ?
    GROUP BY city
""", [month])

revenue = trend.loc[trend["month"] == month, "revenue"].iloc[0]
st.metric("Paid revenue", f"${revenue:,.0f}")
st.altair_chart(
    alt.Chart(trend, title="Paid revenue by month")
    .mark_line(point=True)
    .encode(x=alt.X("month:O", title=None), y=alt.Y("revenue:Q", title="USD"))
)
st.altair_chart(
    alt.Chart(by_city, title="Paid revenue by city")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="USD"), y=alt.Y("city:N", sort="-x", title=None))
)
```
**Check.** For the latest month and for 2025-12, on both datasets, the KPI is right and the bars add up to it. The order on the page is selectbox, metric, line, bar. The untouched file fails both.
```python wrong
import os

import altair as alt
import duckdb
import streamlit as st


def query(sql, params=None):
    with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
        return con.execute(sql, params).df()


trend = query("""SELECT strftime(created_at, '%Y-%m') AS month, sum(amount) AS revenue
                 FROM fct_bookings WHERE status = 'paid' GROUP BY month ORDER BY month DESC""")
month = st.selectbox("Month", trend["month"], key="month")
by_city = query("""SELECT city, sum(amount) AS revenue FROM fct_bookings JOIN dim_listings USING (listing_id)
                   WHERE status = 'paid' AND created_at >= DATE '2026-03-01' GROUP BY city""")
st.metric("Paid revenue", f"${trend.loc[trend['month'] == month, 'revenue'].iloc[0]:,.0f}")
st.altair_chart(alt.Chart(trend).mark_line().encode(x="month:O", y="revenue:Q"))
st.altair_chart(alt.Chart(by_city).mark_bar().encode(x="revenue:Q", y="city:N"))
```
```python test
import pytest

from verifier.checks import KINDS, charts, check_metric, mark, no_error, run_app, scalar, widget

APP = "exercises/stage6/one_page.py"


@pytest.mark.parametrize("kind", KINDS)
def test_bars_add_up_to_the_kpi(kind):
    at = run_app(APP, kind)
    for month in ("2026-03", "2025-12"):
        no_error(widget(at, "selectbox", "month").select(month).run())
        want = scalar(f"SELECT sum(amount) FROM fct_bookings WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = '{month}'", kind)
        check_metric(at, "Paid revenue", want, kind)
        total = sum(data["revenue"].sum() for spec, data in charts(at) if mark(spec) == "bar")
        if abs(total - want) > 1:
            pytest.fail(f"For {month} the city bars add up to {total:,.0f}, but the KPI is {want:,.0f}.")


def test_reading_order():
    at = run_app(APP)
    kinds = [e.type for e in at.main if e.type in ("selectbox", "metric", "vega_lite_chart")]
    if kinds != ["selectbox", "metric", "vega_lite_chart", "vega_lite_chart"] or [mark(s) for s, _ in charts(at)] != ["line", "bar"]:
        pytest.fail("Use this order on the page: month filter, metric, line chart, bar chart.")
```
**Hints.** 1. Compare the two `WHERE` clauses. The city query breaks the paid rule and ignores the chosen month. 2. `strftime(created_at, '%Y-%m') = ?` keeps one month, with `[month]` as the parameters. The page order is the order of the `st.` calls. 3. `WHERE status = 'paid' AND strftime(created_at, '%Y-%m') = ?` and `""", [month])`. Then move the metric above the charts and the line chart above the bar chart.

**Quiz topics.** What goes at the top of a page; how many KPIs; how to read a delta; when to use `delta_color="inverse"`; percent against percentage points; a breakdown that does not add up; how Streamlit decides the page order; rounding for the reader.

## Stage 7 — Test the numbers

### `how_dashboards_break` — lesson — How dashboards break

**Goal.** Know the usual ways a number goes wrong without an error message.
**Outline.** 1. *Silent failures*: the page loads, the number is wrong. 2. *Four causes*: a join that fans out, a load that never ran, a definition changed in one place, an edge date dropped. 3. *Test the metric on a tiny table* you can add up in your head. Three to five rows are enough. 4. *What to test*: the rule (paid only), the edges (first and last day), the empty case. 5. *A test is good if it fails for a broken version.* Break the code on purpose and look. 6. *Reconcile with the source*: compare the dashboard's daily numbers with the fact table and list the days that differ. `<>` never matches `NULL`, so use `IS DISTINCT FROM`.
**Diagram.** A five-row table on the left, the expected total written by hand on the right, and a check mark between them; below it the same table with a broken rule and a cross.
**Worked example.** A test for *paid bookings* (a count) with three rows: two paid, one cancelled, expected 2.

### `metric_test` — exercise — Write tests that catch mistakes

**Goal.** Write tests that fail when a metric is wrong. **Lesson page.** `how_dashboards_break`. **File.** `exercises/stage7/metric_test.py`

```python scaffold
"""Write three tests for paid_revenue.

Each test receives the function to test:
    paid_revenue(con, start, end)  returns the sum of amount for paid bookings
                                   from start to end, both days included, and 0 when there are none.

The checker first runs your tests with the correct function: they must all pass.
Then it swaps in broken functions: for each one, at least one of your tests must fail.

Write a test for each of these:
1. Pending and cancelled bookings are not counted. (The example below is a start, but it is too weak.)
2. Bookings on the first and on the last day are counted.
3. A period without bookings gives 0, not None.

Check it: press v in the course tab. Plain pytest does not work here, because
the checker is what passes paid_revenue to your tests.
"""

import duckdb


def make_bookings(rows):
    """Return a connection with a small fct_bookings table. A row is (date, status, amount)."""
    con = duckdb.connect()
    con.execute("CREATE TABLE fct_bookings (created_at DATE, status VARCHAR, amount INTEGER)")
    con.executemany("INSERT INTO fct_bookings VALUES (?, ?, ?)", rows)
    return con


def test_paid_only(paid_revenue):
    con = make_bookings([("2026-03-10", "paid", 100)])  # TODO: add rows that must not count
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 100


# TODO: def test_first_and_last_day(paid_revenue): ...

# TODO: def test_empty_period(paid_revenue): ...
```
```python solution
import duckdb


def make_bookings(rows):
    con = duckdb.connect()
    con.execute("CREATE TABLE fct_bookings (created_at DATE, status VARCHAR, amount INTEGER)")
    con.executemany("INSERT INTO fct_bookings VALUES (?, ?, ?)", rows)
    return con


def test_paid_only(paid_revenue):
    con = make_bookings([
        ("2026-03-10", "paid", 100),
        ("2026-03-10", "pending", 20),
        ("2026-03-10", "cancelled", 3),
    ])
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 100


def test_first_and_last_day(paid_revenue):
    con = make_bookings([
        ("2026-02-28", "paid", 1000),
        ("2026-03-01", "paid", 100),
        ("2026-03-31", "paid", 20),
        ("2026-04-01", "paid", 3000),
    ])
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 120


def test_empty_period(paid_revenue):
    con = make_bookings([("2026-03-10", "paid", 100)])
    assert paid_revenue(con, "2026-04-01", "2026-04-30") == 0
```
**Check.** The checker imports the learner's file and calls every function whose name starts with `test_`. All of them must pass with the correct function, and there must be at least three. Then five broken versions are tried: one counts pending, one counts cancelled, one drops the first day, one drops the last day, one returns `None` for an empty period. Each must make at least one learner test fail. The untouched file has one test and catches none of them.
```python wrong
def test_a(paid_revenue):
    pass


def test_b(paid_revenue):
    assert True


def test_c(paid_revenue):
    assert paid_revenue is not None
```
```python test
import importlib.util

import pytest

from verifier.checks import ROOT

FILE = "exercises/stage7/metric_test.py"


def version(rule="status = 'paid'", dates="created_at BETWEEN ? AND ?", total="coalesce(sum(amount), 0)"):
    sql = f"SELECT {total} FROM fct_bookings WHERE {rule} AND {dates}"
    return lambda con, start, end: con.execute(sql, [start, end]).fetchall()[0][0]


BROKEN = {
    "counts_pending_bookings": version(rule="status IN ('paid', 'pending')"),
    "counts_cancelled_bookings": version(rule="status IN ('paid', 'cancelled')"),
    "drops_the_first_day": version(dates="created_at > ? AND created_at <= ?"),
    "drops_the_last_day": version(dates="created_at >= ? AND created_at < ?"),
    "returns_None_for_an_empty_period": version(total="sum(amount)"),
}


def learner_tests():
    spec = importlib.util.spec_from_file_location("learner_metric_test", ROOT / FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return {name: f for name, f in vars(module).items() if name.startswith("test_") and callable(f)}


def failures(function):
    failed = {}
    for name, test in learner_tests().items():
        try:
            test(function)
        except (Exception, pytest.fail.Exception) as error:  # an assert or a crash: the test noticed something
            failed[name] = " ".join(f"{type(error).__name__} {error}".split())[:80]
    return failed


def test_your_tests_pass_on_the_correct_metric():
    if len(learner_tests()) < 3:
        pytest.fail(f"Write three tests. The file has {len(learner_tests())}.")
    failed = failures(version())
    if failed:
        pytest.fail(f"These tests fail on the correct function: {failed}")


@pytest.mark.parametrize("mistake", BROKEN)
def test_your_tests_notice(mistake):
    if not failures(BROKEN[mistake]):
        pytest.fail(f"No test fails for a version that {mistake.replace('_', ' ')}.")
```
**Hints.** 1. For each broken version, ask which rows would make it give a different answer. Those rows belong in your table. 2. Use amounts that cannot be mixed up, such as 100, 20 and 3. For the edges, add a paid booking on the first day, on the last day, and one just outside on each side. 3. Edges: `("2026-03-01", "paid", 100)` and `("2026-03-31", "paid", 20)` must give 120. Empty: ask for April when the table only has March, and `assert ... == 0`.

### `reconcile_to_source` — exercise — Find the days that do not match

**Goal.** List every day where the dashboard differs from the source, including missing ones. **Lesson page.** `how_dashboards_break`. **File.** `exercises/stage7/reconcile_to_source.sql`

```sql scaffold
-- Every night, the dashboard saves its daily paid revenue in dash_daily_revenue (day, revenue).
-- Linh found a day that looks too high. Find every wrong day in Q1 2026.
--
-- Return one row for each day where the two numbers differ, with the columns:
--   day
--   source_revenue      paid revenue from fct_bookings
--   dashboard_revenue   revenue from dash_daily_revenue, NULL when the day is missing there
-- A correct dashboard would give no rows at all. This one gives three.
--
-- Run it:  python run_sql.py exercises/stage7/reconcile_to_source.sql
-- Check it: save, then press v in the course tab.

WITH source AS (
    SELECT created_at AS day, sum(amount) AS source_revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY day
)
SELECT s.day, s.source_revenue, d.revenue AS dashboard_revenue
FROM source AS s
JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue <> d.revenue;
```
```sql solution
WITH source AS (
    SELECT created_at AS day, sum(amount) AS source_revenue
    FROM fct_bookings
    WHERE status = 'paid' AND created_at BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
    GROUP BY day
)
SELECT s.day, s.source_revenue, d.revenue AS dashboard_revenue
FROM source AS s
LEFT JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue IS DISTINCT FROM d.revenue;
```
**Check.** Three rows: 2026-01-20 (41,280 against 82,560, doubled), 2026-02-14 (41,660 against `NULL`, load never ran) and 2026-03-09 (27,637 against 32,758, pending included). The untouched file finds two of them.
```sql wrong
WITH source AS (
    SELECT created_at AS day, sum(amount) AS source_revenue FROM fct_bookings
    WHERE status = 'paid' AND created_at >= DATE '2026-01-01' GROUP BY day
)
SELECT s.day, s.source_revenue, d.revenue AS dashboard_revenue
FROM source AS s LEFT JOIN dash_daily_revenue AS d ON d.day = s.day
WHERE s.source_revenue <> d.revenue;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_wrong_days(kind):
    check_sql("exercises/stage7/reconcile_to_source.sql", """
        WITH s AS (SELECT created_at AS day, sum(amount) AS source_revenue
                   FROM fct_bookings WHERE status = 'paid' AND created_at >= '2026-01-01' GROUP BY created_at)
        SELECT s.day, source_revenue, d.revenue AS dashboard_revenue
        FROM s LEFT JOIN dash_daily_revenue d ON d.day = s.day
        WHERE d.revenue IS NULL OR d.revenue <> source_revenue""", kind)
```
**Hints.** 1. The query finds two days. The third is not in `dash_daily_revenue` at all, so the join throws it away. 2. `LEFT JOIN` keeps the day, but then `d.revenue` is `NULL`, and `<>` with `NULL` is never true. 3. Use `LEFT JOIN` and `WHERE s.source_revenue IS DISTINCT FROM d.revenue`.

### `test_an_app` — lesson — Test an app without a browser

**Goal.** Drive a Streamlit app from Python.
**Outline.** 1. *AppTest* runs an app in memory: `from streamlit.testing.v1 import AppTest`, then `at = AppTest.from_file("app.py", default_timeout=30).run()`. 2. *Read the page*: `at.metric[0].value`, `at.title[0].value`, `at.dataframe[0].value`. 3. *Act like a user*: `at.selectbox(key="city").select("Hanoi").run()`. Without `.run()` nothing happens. `at.selectbox(key="city").options` is the list of choices. 4. *An error in the app does not fail your test.* It lands in `at.exception`, so check `assert not at.exception` after each run. Reading an element that was never drawn, such as `at.metric[0]`, raises `IndexError`. `from_file` resolves a relative path from the folder of the calling file. 5. *What to test*: the page opens, the key number is right, a filter changes the number, every option works. 6. *Limits*: AppTest does not draw the page. It has no `at.altair_chart`, and it cannot tell you that a chart is ugly.
**Diagram.** A test script on the left with three arrows to a headless app: run, select, read.
**Worked example.** A test for `exercises/stage0/hello_app.py` (it needs that exercise finished): title `Homestay`, metric `120`.

### `app_test` — exercise — Test the revenue app

**Goal.** Write app tests that notice wrong numbers and crashes. **Lesson page.** `test_an_app`. **File.** `exercises/stage7/app_test.py`

```python scaffold
"""Write three tests for apps/revenue_app.py. Read that file first.

Each test receives the path of the app to test. The checker runs your tests with the correct app,
then with broken copies of it. For each broken copy, at least one of your tests must fail.

1. The page opens without an error and shows a paid revenue of $1,200,000.
2. After choosing Hanoi, the paid revenue is $394,020.
3. Every option in the city filter works without an error.

Check it: press v in the course tab. Plain pytest does not work here, because
the checker is what passes app_path to your tests.
"""

from streamlit.testing.v1 import AppTest


def test_opens(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    assert at.metric[0].label == "Paid revenue"  # TODO: check for errors, and check the value


# TODO: def test_hanoi(app_path): ...

# TODO: def test_every_city(app_path): ...
```
```python solution
from streamlit.testing.v1 import AppTest


def test_opens(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    assert not at.exception
    assert at.metric[0].value == "$1,200,000"


def test_hanoi(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    at.selectbox(key="city").select("Hanoi").run()
    assert not at.exception
    assert at.metric[0].value == "$394,020"


def test_every_city(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    for city in at.selectbox(key="city").options:
        at.selectbox(key="city").select(city).run()
        assert not at.exception, city
```
**Check.** The same method as `metric_test`. The broken copies are made from `apps/revenue_app.py` by replacing one line: one also counts pending bookings, one ignores the city, one raises an error for Hoi An only (not the last option, so the check must be inside the loop). The untouched file has one test, which passes on every broken copy.
```python wrong
from streamlit.testing.v1 import AppTest


def test_opens(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    assert not at.exception
    assert at.metric[0].value == "$1,200,000"


def test_hanoi(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    at.selectbox(key="city").select("Hanoi").run()
    assert not at.exception
    assert at.metric[0].value == "$394,020"


def test_every_city(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    for city in at.selectbox(key="city").options:
        at.selectbox(key="city").select(city).run()
    assert not at.exception
```
```python test
import importlib.util
import os

import pytest

from verifier.checks import ROOT, db

FILE = "exercises/stage7/app_test.py"
BROKEN = {
    "counts_pending_bookings": ("status = 'paid'", "status IN ('paid', 'pending')"),
    "ignores_the_city_filter": ("OR city = ?)", "OR ? IS NOT NULL)"),
    "stops_with_an_error_for_Hoi_An": ("row = query(", "if city == 'Hoi An':\n    raise ValueError('no data')\nrow = query("),
}


def learner_tests():
    spec = importlib.util.spec_from_file_location("learner_app_test", ROOT / FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return {name: f for name, f in vars(module).items() if name.startswith("test_") and callable(f)}


def failures(tmp_path, old="", new=""):
    os.environ["HOMESTAY_DB"] = db()
    source = (ROOT / "apps" / "revenue_app.py").read_text()
    assert old in source, "apps/revenue_app.py has changed. Restore it with: git checkout apps/revenue_app.py"
    app = tmp_path / "app.py"
    app.write_text(source.replace(old, new) if old else source)
    failed = {}
    for name, test in learner_tests().items():
        try:
            test(str(app))
        except (Exception, pytest.fail.Exception) as error:
            failed[name] = " ".join(f"{type(error).__name__} {error}".split())[:80]
    return failed


def test_your_tests_pass_on_the_correct_app(tmp_path):
    if len(learner_tests()) < 3:
        pytest.fail(f"Write three tests. The file has {len(learner_tests())}.")
    failed = failures(tmp_path)
    if failed:
        pytest.fail(f"These tests fail on the correct app: {failed}")


@pytest.mark.parametrize("mistake", BROKEN)
def test_your_tests_notice(mistake, tmp_path):
    if not failures(tmp_path, *BROKEN[mistake]):
        pytest.fail(f"No test fails for an app that {mistake.replace('_', ' ')}.")
```
**Hints.** 1. A crash inside the app does not stop your test. Look at `at.exception` after every `.run()`. 2. Change the filter with `at.selectbox(key="city").select("Hanoi").run()`, then read `at.metric[0].value`. The value is text: `"$394,020"`. 3. For the third test, loop over `at.selectbox(key="city").options`, select each one, `.run()`, and `assert not at.exception`.

**Quiz topics.** A silent failure; why test on a tiny table; when a test is worth having; edge dates; `<>` against `IS DISTINCT FROM`; what `AppTest` cannot see; why `at.exception` needs a check; what `.run()` does after `.select()`.

## Stage 8 — Keep it trusted

### `trust_signals` — lesson — What readers need to see

**Goal.** Put the answers to "how new, what does it mean, who do I ask" on the page.
**Outline.** 1. *Freshness*: "Data through 2026-03-31" is the last booking date in the data. "Updated at 05:10" only says that a job ran. Show the first. 2. *Warn when it is old*: choose a limit from how often the data loads. This course uses more than 2 days. 3. *Definitions on the page*: `help=` on `st.metric` shows a tooltip, and an `st.expander` holds the full list. Both read from one file, `metrics/metrics.yml`. 4. *An owner*: one name for each metric and dashboard. 5. *Retire dashboards*: an unused page still gets found, believed and maintained. Check views every quarter. 6. *Tell readers when a definition changes*: the date, the old rule, the new rule.
**Diagram.** A dashboard screen with three callouts: the freshness note, the definition tooltip, the owner's name.
**Worked example.** One entry of `metrics/metrics.yml` (Paid bookings) and the tooltip it becomes.

### `freshness_note` — exercise — Say how fresh the data is

**Goal.** Show the date the data reaches and warn when it is old. **Lesson page.** `trust_signals`. **File.** `exercises/stage8/freshness_note.py`

```python scaffold
"""Tell the reader how fresh the data is.

Run it: streamlit run exercises/stage8/freshness_note.py
Try an old page too:   HOMESTAY_TODAY=2026-04-09 streamlit run exercises/stage8/freshness_note.py
1. Always show st.caption("Data through 2026-03-31"), with the last booking date from the data.
2. When that date is more than 2 days before TODAY, also show st.warning("The data is 9 days old."),
   with the real number of days.
"""

import os
from datetime import date

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
# The practice data ends in March 2026, so "today" is fixed. A real app uses date.today().
TODAY = date.fromisoformat(os.environ.get("HOMESTAY_TODAY", "2026-04-01"))

st.title("Homestay revenue")

with duckdb.connect(DB, read_only=True) as con:
    data_through = con.execute("SELECT max(created_at) FROM fct_bookings").fetchone()[0]

st.caption("Data through today")  # TODO: the real date, and the warning
```
```python solution
import os
from datetime import date

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
TODAY = date.fromisoformat(os.environ.get("HOMESTAY_TODAY", "2026-04-01"))

st.title("Homestay revenue")

with duckdb.connect(DB, read_only=True) as con:
    data_through = con.execute("SELECT max(created_at) FROM fct_bookings").fetchone()[0]

st.caption(f"Data through {data_through}")
age = (TODAY - data_through).days
if age > 2:
    st.warning(f"The data is {age} days old.")
```
**Check.** Five runs: today 1 day after the data (caption, no warning), exactly 2 days (no warning), 3 and 9 days (warning with the number), and a copy of the data that ends on 2026-03-20 with today 2026-04-01 (caption `2026-03-20`, warning with `12`). The untouched file shows no date.
```python wrong
import os
from datetime import date

import duckdb
import streamlit as st

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
TODAY = date.fromisoformat(os.environ.get("HOMESTAY_TODAY", "2026-04-01"))

st.title("Homestay revenue")

with duckdb.connect(DB, read_only=True) as con:
    data_through = con.execute("SELECT max(created_at) FROM fct_bookings").fetchone()[0]

st.caption(f"Data through {data_through}")
age = (TODAY - data_through).days
if age >= 7:
    st.warning(f"The data is {age} days old.")
```
```python test
import re
import shutil

import duckdb
import pytest

from verifier.checks import db, run_app

APP = "exercises/stage8/freshness_note.py"


def check_page(through, age, **env):
    at = run_app(APP, **env)
    if not any(f"Data through {through}" in c.value for c in at.caption):
        pytest.fail(f'Expected st.caption("Data through {through}") when the last booking is on {through}.')
    days = [re.findall(r"\d+", w.value) for w in at.warning]
    if age <= 2 and days:
        pytest.fail(f"No warning is needed when the data is {age} days old.")
    if age > 2 and days != [[str(age)]]:
        pytest.fail(f"Show one st.warning with the number of days ({age}) when the data is {age} days old.")


@pytest.mark.parametrize("today, age", [("2026-04-01", 1), ("2026-04-02", 2), ("2026-04-03", 3), ("2026-04-09", 9)])
def test_note_and_warning(today, age):
    check_page("2026-03-31", age, HOMESTAY_TODAY=today)


def test_late_load(tmp_path):
    copy = shutil.copy(db(), tmp_path / "late.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("DELETE FROM fct_bookings WHERE created_at > DATE '2026-03-20'")
    check_page("2026-03-20", 12, HOMESTAY_DB=str(copy), HOMESTAY_TODAY="2026-04-01")
```
**Hints.** 1. `data_through` already holds the date. Put it in the caption. 2. Subtracting two dates gives a duration. Its `.days` is a whole number. 3. `age = (TODAY - data_through).days`, then `if age > 2:` and `st.warning(f"The data is {age} days old.")`

### `definitions_panel` — exercise — Definitions on the page

**Goal.** Show each definition from one shared file. **Lesson page.** `trust_signals`. **File.** `exercises/stage8/definitions_panel.py`

```python scaffold
"""Put the definitions where the numbers are.

Run it: streamlit run exercises/stage8/definitions_panel.py
metrics/metrics.yml holds the label, description and owner of each metric. Read that file first.
1. Give each metric its description as a tooltip: st.metric(..., help=...).
2. Below the numbers, add st.expander("Definitions"). For each metric in the file, show the label,
   the description and the owner.
Do not copy the text into this file: when someone edits metrics.yml, the page must change too.
"""

import os
from pathlib import Path

import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")

definitions = {m["label"]: m for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

with duckdb.connect(DB, read_only=True) as con:
    revenue, bookings = con.execute("""
        SELECT sum(amount), count(*)
        FROM fct_bookings
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    """).fetchone()

values = {
    "Paid revenue": f"${revenue:,.0f}",
    "Paid bookings": f"{bookings:,}",
    "Average booking value": f"${revenue / bookings:,.0f}",
}

st.title("March 2026")
for column, (label, value) in zip(st.columns(3), values.items()):
    column.metric(label, value)  # TODO: the tooltip

# TODO: the expander
```
```python solution
import os
from pathlib import Path

import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")

definitions = {m["label"]: m for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

with duckdb.connect(DB, read_only=True) as con:
    revenue, bookings = con.execute("""
        SELECT sum(amount), count(*)
        FROM fct_bookings
        WHERE status = 'paid' AND created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'
    """).fetchone()

values = {
    "Paid revenue": f"${revenue:,.0f}",
    "Paid bookings": f"{bookings:,}",
    "Average booking value": f"${revenue / bookings:,.0f}",
}

st.title("March 2026")
for column, (label, value) in zip(st.columns(3), values.items()):
    column.metric(label, value, help=definitions[label]["description"])

with st.expander("Definitions"):
    for metric in definitions.values():
        st.markdown(f"**{metric['label']}**: {metric['description']} Owner: {metric['owner']}")
```
**Check.** The test runs the app with a changed copy of `metrics.yml` (new descriptions and owners). Each metric's `help` must equal the new description, and the text inside the `Definitions` expander must contain every label, description and owner. The untouched file has no tooltips and no expander.
```python test
import pytest
import yaml

from verifier.checks import ROOT, metric, run_app

APP = "exercises/stage8/definitions_panel.py"
SHOWS_TEXT = ("markdown", "caption", "text", "header", "subheader", "info", "table", "dataframe")


@pytest.fixture
def page(tmp_path):
    data = yaml.safe_load((ROOT / "metrics" / "metrics.yml").read_text())
    for n, m in enumerate(data["metrics"]):
        m["description"] = f"Changed description number {n}."
        m["owner"] = f"Owner{n}"
    path = tmp_path / "metrics.yml"
    path.write_text(yaml.safe_dump(data))
    return run_app(APP, HOMESTAY_METRICS=str(path)), data["metrics"]


def test_tooltips(page):
    at, metrics = page
    for m in metrics:
        if metric(at, m["label"]).help != m["description"]:
            pytest.fail(f"Pass the description of {m['label']} from metrics.yml as help=.")


def test_definitions_expander(page):
    at, metrics = page
    panels = [e for e in at.expander if e.label == "Definitions"]
    if len(panels) != 1:
        pytest.fail('Add one st.expander("Definitions").')
    shown = [e.value for kind in SHOWS_TEXT for e in panels[0].get(kind)]
    text = " ".join(v.to_csv() if hasattr(v, "to_csv") else str(v) for v in shown)
    for m in metrics:
        for field in ("label", "description", "owner"):
            if m[field] not in text:
                pytest.fail(f"The expander must show the {field} of {m['label']}, read from metrics.yml.")
```
**Hints.** 1. `definitions` is already loaded. `definitions["Paid revenue"]["description"]` is the text you need. 2. Inside the loop, use the variable `label` as the key. For the expander, write `with st.expander("Definitions"):` and loop over `definitions.values()`. 3. `column.metric(label, value, help=definitions[label]["description"])`, and in the expander `st.markdown(f"**{metric['label']}**: {metric['description']} Owner: {metric['owner']}")`

### `audit_dashboards` — exercise — Which dashboards should go?

**Goal.** Turn a hygiene rule into a list of actions. **Lesson page.** `trust_signals`. **File.** `exercises/stage8/audit_dashboards.sql`

```sql scaffold
-- The company has ten dashboards. The table dashboard_catalog lists them:
--   dashboard_id, title, owner (NULL when nobody owns it), views_90d (views in the last 90 days)
--
-- Return one row for each dashboard with the columns dashboard_id, title and action:
--   retire       nobody opened it in the last 90 days, with or without an owner
--   find owner   people use it, but it has no owner
--   keep         everything else
--
-- Run it:  python run_sql.py exercises/stage8/audit_dashboards.sql
-- Check it: save, then press v in the course tab.

SELECT
    dashboard_id,
    title,
    CASE
        WHEN owner = NULL THEN 'find owner'  -- TODO: two problems are hiding here
        ELSE 'keep'
    END AS action
FROM dashboard_catalog;
```
```sql solution
SELECT
    dashboard_id,
    title,
    CASE
        WHEN views_90d = 0 THEN 'retire'
        WHEN owner IS NULL THEN 'find owner'
        ELSE 'keep'
    END AS action
FROM dashboard_catalog;
```
**Check.** Ten rows. Retire: 1 and 10. Find owner: 4, 6 and 9. The rest keep. Dashboard 1 has no owner and no views, so the order of the `WHEN` lines matters. The untouched file marks everything `keep`, because `owner = NULL` is never true.
```sql wrong
SELECT dashboard_id, title,
       CASE WHEN owner IS NULL THEN 'find owner' WHEN views_90d = 0 THEN 'retire' ELSE 'keep' END AS action
FROM dashboard_catalog;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_actions(kind):
    check_sql("exercises/stage8/audit_dashboards.sql", """
        SELECT dashboard_id, title, if(views_90d = 0, 'retire', if(owner IS NULL, 'find owner', 'keep')) AS action
        FROM dashboard_catalog""", kind)
```
**Hints.** 1. `= NULL` is never true in SQL. And one of the three actions is missing. 2. `CASE` stops at the first `WHEN` that is true. A dashboard that nobody opens is retired even if it has no owner, so that rule comes first. 3. `WHEN views_90d = 0 THEN 'retire' WHEN owner IS NULL THEN 'find owner' ELSE 'keep'`

### `ship_dashboard` — exercise — Ship the dashboard

**Goal.** Combine everything into one page that Linh can trust. **Lesson page.** `trust_signals`. **File.** `exercises/stage8/ship_dashboard.py`

```python scaffold
"""Your final dashboard: paid revenue for Linh.

Run it: streamlit run exercises/stage8/ship_dashboard.py
The helpers are ready. Build the page in this order:
1. st.title("Homestay revenue"), then st.caption("Data through ...") with the last booking date.
2. A selectbox with key="city": "All cities" first, then the cities from the database.
3. Three metrics for March 2026 and the chosen city: Paid revenue, Paid bookings, Average booking value.
   Each has its description from metrics.yml as help=.
4. A line chart of paid revenue by month for the chosen city (15 months; columns month and revenue).
5. A bar chart of March 2026 paid revenue by channel for the chosen city (columns channel and revenue),
   revenue on x and channel on y, starting at zero, largest first.
   The bars must add up to the Paid revenue metric.
"""

import os
from pathlib import Path

import altair as alt
import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")
MARCH = "created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'"
# One definition for the whole page. Every query below reads from it.
PAID = """
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND (? = 'All cities' OR city = ?)
"""


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


help_text = {m["label"]: m["description"] for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

st.title("Homestay revenue")
# TODO: the rest of the page. Example of a query on the shared definition:
# march = query(f"SELECT sum(amount) AS revenue, count(*) AS bookings {PAID} AND {MARCH}", [city, city]).iloc[0]
```
```python solution
import os
from pathlib import Path

import altair as alt
import duckdb
import streamlit as st
import yaml

DB = os.environ.get("HOMESTAY_DB", "data/homestay.duckdb")
METRICS = os.environ.get("HOMESTAY_METRICS", "metrics/metrics.yml")
MARCH = "created_at BETWEEN DATE '2026-03-01' AND DATE '2026-03-31'"
PAID = """
    FROM fct_bookings
    JOIN dim_listings USING (listing_id)
    WHERE status = 'paid' AND (? = 'All cities' OR city = ?)
"""


@st.cache_data(ttl=600)
def query(sql, params=None):
    with duckdb.connect(DB, read_only=True) as con:
        return con.execute(sql, params).df()


help_text = {m["label"]: m["description"] for m in yaml.safe_load(Path(METRICS).read_text())["metrics"]}

st.title("Homestay revenue")
last = query("SELECT max(created_at) AS last FROM fct_bookings")["last"][0]
st.caption(f"Data through {last:%Y-%m-%d}")

cities = query("SELECT DISTINCT city FROM dim_listings ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All cities", *cities], key="city")

march = query(f"SELECT sum(amount) AS revenue, count(*) AS bookings {PAID} AND {MARCH}", [city, city]).iloc[0]
values = {
    "Paid revenue": f"${march['revenue']:,.0f}",
    "Paid bookings": f"{march['bookings']:,.0f}",
    "Average booking value": f"${march['revenue'] / march['bookings']:,.0f}",
}
for column, (label, value) in zip(st.columns(3), values.items()):
    column.metric(label, value, help=help_text[label])

by_month = query(
    f"SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue {PAID} GROUP BY month ORDER BY month",
    [city, city],
)
st.altair_chart(
    alt.Chart(by_month, title=f"Paid revenue by month: {city}")
    .mark_line(point=True)
    .encode(x=alt.X("month:T", title=None), y=alt.Y("revenue:Q", title="Paid revenue (USD)"))
)

by_channel = query(f"SELECT channel, sum(amount) AS revenue {PAID} AND {MARCH} GROUP BY channel", [city, city])
st.altair_chart(
    alt.Chart(by_channel, title=f"Paid revenue by channel, March 2026: {city}")
    .mark_bar()
    .encode(x=alt.X("revenue:Q", title="Paid revenue (USD)"), y=alt.Y("channel:N", sort="-x", title=None))
)
```
**Check.** AppTest selects All cities, Da Nang and Hue on both datasets. Each time: the three metrics are right and carry their tooltip, the line chart has 15 months that match the database, and the bars are horizontal, start at zero, are sorted largest first and add up to the KPI. Other tests check the title, the order selectbox, metrics, line, bar, and, on a copy with other data, that the caption date and the cities are read from the database. The untouched file has only the title.
```python wrong
import os

import altair as alt
import duckdb
import streamlit as st

with duckdb.connect(os.environ.get("HOMESTAY_DB", "data/homestay.duckdb"), read_only=True) as con:
    rows = con.execute("SELECT * FROM fct_bookings JOIN dim_listings USING (listing_id) WHERE status = 'paid'").df()
st.title("Homestay revenue")
st.caption("Data through 2026-03-31")
city = st.selectbox("City", ["All cities", *sorted(rows["city"].unique())], key="city")
march = rows[(rows["created_at"] >= "2026-03-01") & ((rows["city"] == city) | (city == "All cities"))]
st.metric("Paid revenue", f"${march['amount'].sum():,.0f}")
st.metric("Paid bookings", f"{len(march):,}")
st.metric("Average booking value", f"${march['amount'].mean():,.0f}")
```
```python test
import shutil

import duckdb
import pytest
import yaml

from verifier.checks import (KINDS, ROOT, charts, check_metric, db, largest_first, mark, metric, no_error, run_app,
                             scalar, widget, zero_based)

APP = "exercises/stage8/ship_dashboard.py"
METRICS = {"Paid revenue": "sum(amount)", "Paid bookings": "count(*)", "Average booking value": "avg(amount)"}


def paid(value, city, kind, extra=""):
    rule = "" if city == "All cities" else f"AND city = '{city}'"
    return scalar(f"""SELECT {value} FROM fct_bookings JOIN dim_listings USING (listing_id)
                      WHERE status = 'paid' {rule} {extra}""", kind)


def drawn(at, kind_of_mark):
    found = [(spec, data) for spec, data in charts(at) if mark(spec) == kind_of_mark]
    return found[0] if len(found) == 1 else pytest.fail(f"The page needs one {kind_of_mark} chart. Found {len(found)}.")


@pytest.mark.parametrize("kind", KINDS)
def test_every_part_follows_the_city(kind):
    at = run_app(APP, kind)
    march = "AND created_at BETWEEN '2026-03-01' AND '2026-03-31'"
    for city in ("All cities", "Da Nang", "Hue"):
        no_error(widget(at, "selectbox", "city").select(city).run())
        for label, value in METRICS.items():
            check_metric(at, label, paid(value, city, kind, march), kind)
        _, trend = drawn(at, "line")
        if len(trend) != 15 or abs(trend["revenue"].sum() - paid("sum(amount)", city, kind)) > 1:
            pytest.fail(f"The line chart must show 15 months of paid revenue for {city}.")
        spec, bars = drawn(at, "bar")
        if abs(bars["revenue"].sum() - paid("sum(amount)", city, kind, march)) > 1:
            pytest.fail(f"The channel bars do not add up to the Paid revenue metric for {city}.")
        x, y = spec["encoding"].get("x", {}), spec["encoding"].get("y", {})
        if (x.get("field"), y.get("field")) != ("revenue", "channel"):
            pytest.fail("In the bar chart, put revenue on x and channel on y.")
        if not zero_based(x) or not largest_first(y, bars):
            pytest.fail('Start the bars at zero and sort them, largest first: alt.Y("channel:N", sort="-x").')


def test_page():
    at = run_app(APP)
    if [t.value for t in at.title] != ["Homestay revenue"]:
        pytest.fail('Keep the title "Homestay revenue".')
    if not any("Data through 2026-03-31" in c.value for c in at.caption):
        pytest.fail('Add st.caption with "Data through" and the last booking date.')
    for m in yaml.safe_load((ROOT / "metrics" / "metrics.yml").read_text())["metrics"]:
        if metric(at, m["label"]).help != m["description"]:
            pytest.fail(f"Pass the description of {m['label']} as help=.")


def test_page_reads_the_data(tmp_path):
    copy = shutil.copy(db(), tmp_path / "late.duckdb")
    with duckdb.connect(str(copy)) as con:
        con.execute("DELETE FROM fct_bookings WHERE created_at > DATE '2026-03-20'")
        con.execute("UPDATE dim_listings SET city = 'Can Tho' WHERE city = 'Hue'")
    at = run_app(APP, HOMESTAY_DB=str(copy))
    if not any("Data through 2026-03-20" in c.value for c in at.caption):
        pytest.fail("Read the date in the caption from the data: the last booking date, not a typed date.")
    options = list(widget(at, "selectbox", "city").options)
    if options[0] != "All cities" or "Can Tho" not in options:
        pytest.fail('The options are "All cities" first, then the cities read from the database.')


def test_reading_order():
    order = []

    def walk(block):
        for child in block.children.values():
            if child.type in ("selectbox", "metric", "vega_lite_chart"):
                order.append(child.type)
            if hasattr(child, "children"):
                walk(child)

    at = run_app(APP)
    walk(at.main)
    if order != ["selectbox"] + ["metric"] * 3 + ["vega_lite_chart"] * 2 or [mark(s) for s, _ in charts(at)] != ["line", "bar"]:
        pytest.fail("Use this order: city filter, three metrics, line chart, bar chart.")
```
**Hints.** 1. You have built every part before: the caption in this stage, the filter in Stage 5, the metrics in Stage 6, the charts in Stage 4. Add one part, press `v`, then add the next. 2. Every query needs `{PAID}` and the parameters `[city, city]`. The metrics and the channel bars also need `AND {MARCH}`. The trend does not. 3. Trend: `query(f"SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue {PAID} GROUP BY month ORDER BY month", [city, city])`. Channels: `query(f"SELECT channel, sum(amount) AS revenue {PAID} AND {MARCH} GROUP BY channel", [city, city])`. Encode the bars with `x="revenue:Q", y=alt.Y("channel:N", sort="-x")`.

**Quiz topics.** "Data through" against "updated at"; how to choose the warning limit; where definitions live; what `help=` does; why each dashboard needs an owner; when to retire a dashboard; `= NULL` in SQL; how to announce a changed definition.

## Stage 9 — Judge a BI tool

### `five_questions` — lesson — Five questions for any BI tool

**Goal.** Judge a tool by how it fits the team, not by its demo.
**Outline.** 1. *A BI (business intelligence) tool* lets people read, filter and share data without writing an app. 2. *The five questions*: Does it speak SQL to your warehouse? Where does the data live: queried in place, or copied into the tool? Who does the work: analysts, engineers or everyone? Does it have a modeling layer, where a metric is defined once? Was it built for ETL (clean first, load small extracts) or ELT (load everything, transform in the warehouse)? 3. *Why the fourth matters most*: without it, Hoa and Bao write two definitions again. 4. *When a Streamlit app is enough*: a few pages, a team that writes Python, unusual interaction. *When it is not*: many readers who want to build their own charts, row-level permissions, scheduled emails.
**Diagram.** A checklist with five boxes held next to a tool labelled "any BI tool", the fourth box highlighted.
**Worked example.** The five questions answered for the Streamlit app from Stage 8: speaks SQL, yes; data stays in DuckDB; needs someone who writes Python; no modeling layer of its own (this course used `metrics.yml` and one shared SQL string); fits ELT.
**Note for the builder.** Use no real product names. Claims about vendors go out of date.

### `match_the_question` — exercise — Which question does this answer?

**Goal.** Hear a complaint and name the question that would have caught it. **Lesson page.** `five_questions`. **File.** `exercises/stage9/match_the_question.yml`

```yaml scaffold
# Each line is something people said a year after buying a BI tool.
# Write the question that would have caught the problem. Use each one once:
#   speaks_sql                does it speak SQL to our warehouse?
#   data_stays_in_warehouse   is the data queried in place, not copied?
#   team_can_run_it           can the people we have do the work?
#   modeling_layer            can we define a metric once?
#   fits_elt                  does it work on raw tables transformed in the warehouse?
#
# Check it: save the file, then press v in the course tab.

# "Marketing and sales both have a chart called Revenue. They show 1.20M and 1.35M."
two_revenues: TODO

# "The numbers in the tool are from yesterday's extract. The warehouse is already right."
stale_copy: TODO

# "Only one engineer can change a chart, and she is on holiday."
one_engineer: TODO

# "We cannot see or reuse the queries. The tool has its own language and hides them."
hidden_queries: TODO

# "It wants small, clean files prepared before loading. We load everything first and clean it later."
clean_files_first: TODO
```
```yaml solution
two_revenues: modeling_layer
stale_copy: data_stays_in_warehouse
one_engineer: team_can_run_it
hidden_queries: speaks_sql
clean_files_first: fits_elt
```
**Check.** Exact match for each line. The untouched file fails on all five.
```yaml wrong
two_revenues: speaks_sql
stale_copy: data_stays_in_warehouse
one_engineer: team_can_run_it
hidden_queries: modeling_layer
clean_files_first: fits_elt
```
```python test
import pytest

from verifier.checks import load_yaml

ANSWERS = {
    "two_revenues": ("modeling_layer", "Two teams defined the same metric twice."),
    "stale_copy": ("data_stays_in_warehouse", "The tool holds its own copy."),
    "one_engineer": ("team_can_run_it", "This is about people."),
    "hidden_queries": ("speaks_sql", "This is about the language between the tool and the warehouse."),
    "clean_files_first": ("fits_elt", "This is about the order of loading and transforming."),
}


@pytest.mark.parametrize("line", ANSWERS)
def test_question(line):
    want, clue = ANSWERS[line]
    if str(load_yaml("exercises/stage9/match_the_question.yml").get(line)).strip().lower() != want:
        pytest.fail(f"{line}: {clue}")
```
**Hints.** 1. Ask what each complaint is about: a definition, a copy, people, a language, or the order of the work. 2. The first one is the argument from Stage 1. The second is about where the data lives. 3. In order: `modeling_layer`, `data_stays_in_warehouse`, `team_can_run_it`. The last two are `speaks_sql` and `fits_elt`; read them again to see which is which.

### `fair_trial` — lesson — Run a fair trial

**Goal.** Compare tools with the same task, weights and must-haves.
**Outline.** 1. *Write the weights before you see the demos.* 2. *Must-haves are not weights*: a tool that fails one is out, whatever its total. 3. *Same task for all*: rebuild the Stage 8 page, with the paid revenue definition, a city filter and a freshness note. 4. *Ask two readers, not only the builders.* 5. *Count the cost of leaving*: can you export the definitions and the queries? 6. *Where to go next*: the capstone course, where you build the whole path from the app database to a dashboard.
**Diagram.** A score table with four made-up tools, one row crossed out for a failed must-have even though its total is second.
**Worked example.** A weighted score by hand for the made-up tool Bamboo: 2×2 + 1×1 + 3×2 + 2×2 + 1×1 = 16.

### `score_tools` — exercise — Score the tools

**Goal.** Combine a must-have with weighted scores. **Lesson page.** `fair_trial`. **File.** `exercises/stage9/score_tools.sql`

```sql scaffold
-- The team tried four tools (the names are made up) and gave each a score from 0 to 3
-- on each of the five questions.
--   tool_scores    tool, question, score
--   tool_weights   question, weight
--
-- Return tool and total (the sum of score * weight), best tool first.
-- modeling_layer is a must-have: leave out every tool that scored 0 on it.
--
-- Run it:  python run_sql.py exercises/stage9/score_tools.sql
-- Check it: save, then press v in the course tab.

SELECT tool, sum(score) AS total  -- TODO: use the weights
FROM tool_scores
GROUP BY tool;
```
```sql solution
SELECT tool, sum(score * weight) AS total
FROM tool_scores
JOIN tool_weights USING (question)
WHERE tool NOT IN (SELECT tool FROM tool_scores WHERE question = 'modeling_layer' AND score = 0)
GROUP BY tool
ORDER BY total DESC;
```
**Check.** Three rows in this order: Harbor 22, Lotus 17, Bamboo 16. Pebble has the second-best total (18) but scores 0 on the must-have. On the second dataset Lotus wins. The untouched file returns four tools.
```sql wrong
SELECT tool, sum(score * weight) AS total
FROM tool_scores JOIN tool_weights USING (question)
WHERE NOT (question = 'modeling_layer' AND score = 0)
GROUP BY tool ORDER BY total DESC;
```
```python test
import pytest

from verifier.checks import KINDS, check_sql


@pytest.mark.parametrize("kind", KINDS)
def test_ranking(kind):
    check_sql("exercises/stage9/score_tools.sql", """
        SELECT tool, sum(score * weight) AS total FROM tool_scores JOIN tool_weights USING (question)
        GROUP BY tool HAVING min(score) FILTER (WHERE question = 'modeling_layer') > 0 ORDER BY total DESC""",
              kind, ordered=True)
```
**Hints.** 1. Three steps: join the weights, remove the tools that fail the must-have, sort. 2. A `WHERE` on `question` removes one row of a tool, not the tool. Find the tools to drop with a subquery. 3. `WHERE tool NOT IN (SELECT tool FROM tool_scores WHERE question = 'modeling_layer' AND score = 0)`, with `sum(score * weight) AS total` and `ORDER BY total DESC`.

**Quiz topics.** The five questions; why the modeling layer matters most; data in place against extracts; when a Streamlit app is enough; must-have against weight; why weights come before demos; a fair trial task; the cost of leaving a tool.
