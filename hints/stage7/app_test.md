## Hint 1

A crash inside the app does not stop your test. Look at `at.exception` after every `.run()`.

Check this file through the course. Plain `pytest` stops with `fixture 'app_path' not found`.

## Hint 2

Change the filter with `at.selectbox(key="city").select("Hanoi").run()`, then read `at.metric[0].value`. The value is text: `"$394,020"`. For the last test, the list of choices is in `at.selectbox(key="city").options`.

## Hint 3

The first two tests check `not at.exception` and the value. The third one loops over every choice:

```python
def test_every_city(app_path):
    at = AppTest.from_file(app_path, default_timeout=30).run()
    for city in at.selectbox(key="city").options:
        at.selectbox(key="city").select(city).run()
        assert not at.exception, city
```
