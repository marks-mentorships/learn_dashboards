"""Write three tests for paid_revenue.

Each test receives the function to test:
    paid_revenue(con, start, end)  returns the sum of amount for paid bookings
                                   from start to end, both days included, and 0 when there are none.

The checker first runs your tests with the correct function: they must all pass.
Then it swaps in broken functions: for each one, at least one of your tests must fail.

Write a test for each of these:
1. Pending and cancelled bookings are not counted. (The example below is a start, but it is too weak.)
2. Bookings on the first and on the last day are counted.
3. A period without bookings gives 0, not None.

Check it: press v in the course tab. Plain pytest does not work here, because
the checker is what passes paid_revenue to your tests.
"""

import duckdb


def make_bookings(rows):
    """Return a connection with a small fct_bookings table. A row is (date, status, amount)."""
    con = duckdb.connect()
    con.execute("CREATE TABLE fct_bookings (created_at DATE, status VARCHAR, amount INTEGER)")
    con.executemany("INSERT INTO fct_bookings VALUES (?, ?, ?)", rows)
    return con


def test_paid_only(paid_revenue):
    con = make_bookings([("2026-03-10", "paid", 100)])  # TODO: add rows that must not count
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 100


# TODO: def test_first_and_last_day(paid_revenue): ...

# TODO: def test_empty_period(paid_revenue): ...
