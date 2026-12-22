# Test an app without a browser

## AppTest

You can test a query with `assert`. A dashboard also has a title, numbers and filters. Clicking through them by hand after every change gets skipped.

**AppTest** is a part of Streamlit that runs an app in memory. No server starts and no browser opens. Your code reads the page and changes the widgets.

![A test script on the left sends three arrows to an app running in memory: 1 run, 2 select Da Nang in the city filter, 3 read the paid revenue, 316,520 dollars.](../../images/stage7/test_an_app/01_script_and_app.png)

```python
from streamlit.testing.v1 import AppTest

at = AppTest.from_file("app.py", default_timeout=30).run()
```

- `from_file` loads the app. A relative path starts from the folder of the file that calls it, not from your terminal.
- `default_timeout=30` allows each run 30 seconds.
- `.run()` runs the app once, from top to bottom. `at` now holds the page.

## Read the page

Each kind of element is a list, in the order the app drew them.

| Code | What you get |
|---|---|
| `at.title[0].value` | the text of the first title |
| `at.metric[0].value` | the value of the first metric, as text |
| `at.dataframe[0].value` | the first table, as a pandas DataFrame |

## Worked example: a test for your first app

This test is for `exercises/stage0/hello_app.py`. It expects the finished app, with its title and metric. If you skipped that exercise, add those two lines first. The task is at the top of the file.

Save this as `test_hello.py` in the course folder:

```python
from streamlit.testing.v1 import AppTest


def test_hello():
    at = AppTest.from_file("exercises/stage0/hello_app.py", default_timeout=30).run()
    assert not at.exception
    assert at.title[0].value == "Homestay"
    assert at.metric[0].value == "120"
```

```bash
python -m pytest -q test_hello.py
```

```
.                                                                        [100%]
1 passed in 0.31s
```

The app shows a number, but `value` is the text `"120"`. Compare text with text.

## Act like a user

Pick a widget by its `key`, choose a value, then run the app again. This test uses the filter of `apps/revenue_app.py`:

```python
from streamlit.testing.v1 import AppTest


def test_da_nang():
    at = AppTest.from_file("apps/revenue_app.py", default_timeout=30).run()
    at.selectbox(key="city").select("Da Nang")
    assert at.metric[0].value == "$1,200,000"  # not run yet: the old page
    at.run()
    assert not at.exception
    assert at.metric[0].value == "$316,520"
```

This test passes. `.select()` only sets the value. **Without `.run()` nothing happens**, and you still read the old page. You normally write both together: `.select("Da Nang").run()`.

To read the choices of a selectbox, use `options`. It is a list of texts. After a run of `apps/revenue_app.py`, `at.selectbox(key="city").options` is:

```
['All cities', 'Da Lat', 'Da Nang', 'Hanoi', 'Ho Chi Minh City', 'Hoi An', 'Hue']
```

You can loop over it as over any other list.

## An app error does not fail your test by itself

When the app crashes, AppTest does not raise the error in your test. It stores it in `at.exception`. Everything drawn before the crash is still on the page.

Save this as `crash_app.py`:

```python
import streamlit as st

st.title("Homestay")
st.metric("Listings", 120)
raise ValueError("the rest of the page is missing")
```

And this as `test_crash.py`:

```python
from streamlit.testing.v1 import AppTest


def test_without_the_check():
    at = AppTest.from_file("crash_app.py", default_timeout=30).run()
    assert at.metric[0].value == "120"


def test_with_the_check():
    at = AppTest.from_file("crash_app.py", default_timeout=30).run()
    assert not at.exception
```

Run `python -m pytest -q test_crash.py`. The output is long. It ends like this:

```
FAILED test_crash.py::test_with_the_check - assert not ElementList(_list=[Exc...
1 failed, 1 passed in 0.37s
```

The first test passed although the app is broken. A check on something drawn after the crash would fail, because the element is not there. Do not rely on that. Write `assert not at.exception` after every run.

Delete `test_count.py`, `test_hello.py`, `test_crash.py` and `crash_app.py` when you are done, if you made them.

## What to test

- The page opens without an error.
- The key number is right.
- A filter changes the number to the right value.
- Every option of a filter works.

## Limits

AppTest does not draw the page. It cannot tell you that a chart is ugly, that labels overlap or that a colour is hard to read. It also has no `at.altair_chart` to read a chart with. Open the app and look at it too.

## Common mistakes

- Forgetting `.run()` after `.select()`.
- Forgetting to check `at.exception`.
- Comparing the text `"$316,520"` with the number `316520`.
- Testing only the choice the page opens with.

In the next exercise, each test receives the path of the app as `app_path`. The course passes it in, so plain `pytest` stops with `fixture 'app_path' not found`. Check that file through the course.

Press `n` to move on.
