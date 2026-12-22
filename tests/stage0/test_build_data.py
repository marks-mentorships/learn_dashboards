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
