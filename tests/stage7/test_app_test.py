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
