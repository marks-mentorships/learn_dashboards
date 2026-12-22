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
