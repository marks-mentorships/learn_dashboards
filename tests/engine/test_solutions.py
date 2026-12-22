"""Walk the whole course with the real CLI, in a temporary copy.

Every untouched scaffold fails, every answer in tests/wrong/ fails, every answer in tests/solutions/ passes.
One stage: uv run pytest tests/engine/test_solutions.py -k stage2
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from learn_engine import Course

ROOT = Path(__file__).resolve().parents[2]
EXERCISES = [item for item in Course(ROOT, name="smoke").items if item.type == "exercise"]
IGNORED = (".git", ".venv", "__pycache__", ".pytest_cache", "node_modules", "images", "*.duckdb*", "progress.txt")


def item_id(item):
    return f"{Path(item.exercise).parent.name}-{item.id}"


def run(course, *args):
    env = {**os.environ, "PYTHONPATH": str(course), "PYTHONDONTWRITEBYTECODE": "1", "COLUMNS": "200"}
    env.pop("STATE_DIR", None)
    env.pop("COURSE_ROOT", None)
    done = subprocess.run([sys.executable, *args], cwd=course, env=env, capture_output=True, text=True, timeout=600)
    assert done.returncode == 0, done.stdout + done.stderr
    return done.stdout


def verify(course, item, answer=None):
    if answer:
        shutil.copyfile(answer, course / item.exercise)
    (course / "progress.txt").write_text(f"{item.id}\n", encoding="utf-8")
    return run(course, "-m", "cli.main", "verify")


def assert_fails(output, what):
    assert "FAIL" in output and "Exercise passed" not in output, f"{what} must fail\n{output}"


@pytest.fixture(scope="module")
def course(tmp_path_factory):
    folder = tmp_path_factory.mktemp("walk") / "course"
    shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(*IGNORED))
    run(folder, "data/build.py")  # only build_data reads this file
    return folder


@pytest.mark.parametrize("item", EXERCISES, ids=item_id)
def test_exercise(course, item):
    answer = Path(item.exercise).relative_to("exercises")
    assert_fails(verify(course, item, ROOT / item.original), "the untouched scaffold")
    wrong = ROOT / "tests" / "wrong" / answer
    if wrong.exists():
        assert_fails(verify(course, item, wrong), "the answer in tests/wrong/")
    output = verify(course, item, ROOT / "tests" / "solutions" / answer)
    assert "Exercise passed" in output, f"the solution must pass\n{output}"


def test_reset_deletes_the_database(course):
    run(course, "-m", "cli.main", "reset", "--yes")
    assert not (course / "data" / "homestay.duckdb").exists()
    for item in EXERCISES:
        assert (course / item.exercise).read_bytes() == (ROOT / item.original).read_bytes()
