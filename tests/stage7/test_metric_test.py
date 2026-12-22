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
