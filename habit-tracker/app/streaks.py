from datetime import date, timedelta


def current_streak(days: set[date], today: date) -> int:
    """Consecutive days ending today (or yesterday, if today isn't done yet)."""
    d = today if today in days else today - timedelta(days=1)
    count = 0
    while d in days:
        count += 1
        d -= timedelta(days=1)
    return count


def longest_streak(days: set[date]) -> int:
    best = 0
    for d in days:
        if d - timedelta(days=1) not in days:  # d starts a run
            length = 1
            nxt = d + timedelta(days=1)
            while nxt in days:
                length += 1
                nxt += timedelta(days=1)
            best = max(best, length)
    return best