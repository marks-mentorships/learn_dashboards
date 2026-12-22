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
