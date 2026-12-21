from datetime import date

from app.streaks import current_streak, longest_streak

TODAY = date(2026, 12, 21)


def test_no_completions():
    assert current_streak(set(), TODAY) == 0
    assert longest_streak(set()) == 0


def test_streak_including_today():
    days = {date(2026, 12, 19), date(2026, 12, 20), date(2026, 12, 21)}
    assert current_streak(days, TODAY) == 3


def test_streak_still_alive_if_today_not_done():
    days = {date(2026, 12, 19), date(2026, 12, 20)}
    assert current_streak(days, TODAY) == 2


def test_streak_broken_by_gap():
    days = {date(2026, 12, 17), date(2026, 12, 18)}
    assert current_streak(days, TODAY) == 0


def test_longest_streak_finds_best_run():
    days = {date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 3),
            date(2026, 12, 10), date(2026, 12, 11)}
    assert longest_streak(days) == 3