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
