"""dashboards-learn: Learn dashboards and metrics."""

from pathlib import Path

from learn_engine import Course, Hooks, run
from verifier.dashboard import DashboardVerifier

ROOT = Path(__file__).resolve().parent.parent


def delete_database(course: Course, yes: bool) -> None:
    for name in ("homestay.duckdb", "homestay.duckdb.wal"):
        (course.root / "data" / name).unlink(missing_ok=True)


app = run(
    ROOT,
    name="dashboards-learn",
    verifiers={"dashboard": lambda: DashboardVerifier(ROOT)},
    hooks=Hooks(reset_steps=[delete_database]),
    reset_warning="It also deletes data/homestay.duckdb. Build it again with: python data/build.py",
    skip_note="Later exercises do not need this one. They do need the database: python data/build.py",
)

if __name__ == "__main__":
    app()
