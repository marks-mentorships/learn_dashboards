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
