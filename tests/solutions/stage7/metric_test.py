import duckdb


def make_bookings(rows):
    con = duckdb.connect()
    con.execute("CREATE TABLE fct_bookings (created_at DATE, status VARCHAR, amount INTEGER)")
    con.executemany("INSERT INTO fct_bookings VALUES (?, ?, ?)", rows)
    return con


def test_paid_only(paid_revenue):
    con = make_bookings([
        ("2026-03-10", "paid", 100),
        ("2026-03-10", "pending", 20),
        ("2026-03-10", "cancelled", 3),
    ])
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 100


def test_first_and_last_day(paid_revenue):
    con = make_bookings([
        ("2026-02-28", "paid", 1000),
        ("2026-03-01", "paid", 100),
        ("2026-03-31", "paid", 20),
        ("2026-04-01", "paid", 3000),
    ])
    assert paid_revenue(con, "2026-03-01", "2026-03-31") == 120


def test_empty_period(paid_revenue):
    con = make_bookings([("2026-03-10", "paid", 100)])
    assert paid_revenue(con, "2026-04-01", "2026-04-30") == 0
