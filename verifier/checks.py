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
