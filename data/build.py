"""Build data/homestay.duckdb, the practice database. Same seed, same rows, on every machine."""

import math
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "homestay.duckdb"
START, END = date(2025, 1, 1), date(2026, 3, 31)
CITIES = [("Hanoi", 39), ("Da Nang", 30), ("Ho Chi Minh City", 26), ("Hoi An", 14), ("Da Lat", 9), ("Hue", 2)]
# channel: (visits per day at the start, bookings per visit)
CHANNELS = {"direct": (150, 0.080), "search": (420, 0.050), "social": (380, 0.036), "partner": (60, 0.090)}


def build(path=DB_PATH, seed=20260331, march_paid=1_200_000, march_pending=150_000):
    rnd = random.Random(seed).random  # only random(): its stream is stable across Python versions

    def pick(n):
        return int(rnd() * n)

    listings = []
    for city, count in CITIES:
        for n in range(1, count + 1):
            listings.append((len(listings) + 1, f"{city} homestay {n}", city, 70 + 10 * pick(17)))

    visits, bookings = [], []
    for d in range((END - START).days + 1):
        day = START + timedelta(days=d)
        growth = 1 + d / 454
        weekend = 1.25 if day.weekday() >= 4 else 1.0
        for channel, (base, rate) in CHANNELS.items():
            n_visits = round(base * growth * weekend * (0.9 + 0.2 * rnd()))
            if channel == "partner" and day.weekday() == 0:
                n_visits = 0  # partner sites send no traffic on Mondays
            visits.append((day, channel, n_visits))
            if channel == "social" and (day.year, day.month) == (2026, 2):
                rate = rate * 0.4  # the planted problem: social visits stop converting in February
            for _ in range(math.floor(n_visits * rate + rnd())):
                listing = listings[pick(len(listings))]
                nights = 1 + pick(5)
                r = rnd()
                pending_share = 0.12 if (day.year, day.month) == (2026, 3) else 0.02
                status = "cancelled" if r < 0.08 else "pending" if r < 0.08 + pending_share else "paid"
                bookings.append([len(bookings) + 1, 1 + int(6000 * rnd() ** 2), listing[0], day, channel,
                                 status, nights, nights * listing[3]])

    # Make March 2026 land exactly on the two totals of the story.
    for status, target in (("paid", march_paid), ("pending", march_pending)):
        rows = [b for b in bookings if b[5] == status and b[3] >= date(2026, 3, 1)]
        scale = target / sum(b[7] for b in rows)
        for b in rows:
            b[7] = round(b[7] * scale)
        diff = target - sum(b[7] for b in rows)
        for b in rows[: abs(diff)]:
            b[7] += 1 if diff > 0 else -1

    # A saved extract of the dashboard's daily numbers for Q1 2026, with three planted errors.
    daily, day_paid, day_all = [], {}, {}
    for b in bookings:
        if b[3] >= date(2026, 1, 1):
            day_paid[b[3]] = day_paid.get(b[3], 0) + b[7] * (b[5] == "paid")
            day_all[b[3]] = day_all.get(b[3], 0) + b[7] * (b[5] != "cancelled")
    for day in sorted(day_paid):
        if day == date(2026, 2, 14):
            continue  # the load for this day never ran
        value = {date(2026, 1, 20): 2 * day_paid[day], date(2026, 3, 9): day_all[day]}.get(day, day_paid[day])
        daily.append((day, value))

    shift = seed % 5  # moves the owners and view counts, so the second dataset has other answers
    titles = ["Bookings by hour", "City ranking", "Weekly bookings", "Marketing channels", "Nights per stay",
              "Host payouts", "Guest growth", "Weekend demand", "Cancellations", "Partner report"]
    owners = ["an", None, "hoa", "bao", None]
    views = [240, 0, 85, 12, 3]
    catalog = [(n + 1, t, owners[(n + shift) % 5], views[(n + shift + n // 5) % 5]) for n, t in enumerate(titles)]

    questions = ["speaks_sql", "data_stays_in_warehouse", "team_can_run_it", "modeling_layer", "fits_elt"]
    scores = {"Lotus": [3, 3, 2, 3, 3], "Bamboo": [2, 1, 3, 2, 1], "Pebble": [3, 3, 3, 0, 3], "Harbor": [1, 3, 2, 3, 2]}
    if shift:
        scores["Harbor"], scores["Lotus"] = scores["Lotus"], scores["Harbor"]
    tool_scores = [(tool, q, s) for tool, row in scores.items() for q, s in zip(questions, row)]

    frames = {
        "dim_listings": pd.DataFrame(listings, columns=["listing_id", "listing_name", "city", "price_per_night"]),
        "fct_bookings": pd.DataFrame(bookings, columns=["booking_id", "user_id", "listing_id", "created_at",
                                                        "channel", "status", "nights", "amount"]),
        "fct_visits": pd.DataFrame(visits, columns=["visit_date", "channel", "visits"]),
        "dash_daily_revenue": pd.DataFrame(daily, columns=["day", "revenue"]),
        "dashboard_catalog": pd.DataFrame(catalog, columns=["dashboard_id", "title", "owner", "views_90d"]),
        "tool_scores": pd.DataFrame(tool_scores, columns=["tool", "question", "score"]),
        "tool_weights": pd.DataFrame(list(zip(questions, [2, 1, 2, 2, 1])), columns=["question", "weight"]),
    }
    path = Path(path)
    path.unlink(missing_ok=True)
    con = duckdb.connect(str(path))
    for name, frame in frames.items():
        con.register("frame", frame)
        con.execute(f"CREATE TABLE {name} AS SELECT * FROM frame")
        con.unregister("frame")
    con.execute("ALTER TABLE fct_bookings ALTER created_at TYPE DATE")
    con.execute("ALTER TABLE fct_visits ALTER visit_date TYPE DATE")
    con.execute("ALTER TABLE dash_daily_revenue ALTER day TYPE DATE")
    con.close()
    return path


if __name__ == "__main__":
    print(f"built {build()}")
