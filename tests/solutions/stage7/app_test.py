from streamlit.testing.v1 import AppTest


def test_opens(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    assert not at.exception
    assert at.metric[0].value == "$1,200,000"


def test_hanoi(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    at.selectbox(key="city").select("Hanoi").run()
    assert not at.exception
    assert at.metric[0].value == "$394,020"


def test_every_city(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    for city in at.selectbox(key="city").options:
        at.selectbox(key="city").select(city).run()
        assert not at.exception, city
