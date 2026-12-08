"""Time and date

Times of day to seconds or minutes and back, leap years, days in a month,
day of the year, days between dates, weekday and month names.
"""

import datetime
import re


def _time_parts(values, size: int) -> list:
    """Turn ("8:30:15",) or (8, 30, 15) into `size` whole numbers (missing ones are 0)."""
    if len(values) == 1 and isinstance(values[0], str):
        values = [int(part) for part in re.split(r"\D+", values[0]) if part]
    elif len(values) == 1 and isinstance(values[0], (list, tuple)):
        values = list(values[0])
    if not 1 <= len(values) <= size:
        raise ValueError(f"expected 1 to {size} parts (hours, minutes, ...), got {len(values)}")
    return list(values) + [0] * (size - len(values))


def time_to_seconds(*time) -> int:
    """Convert a time of day to the number of seconds since midnight.

    Give the time as text ("h:m:s" or "h:m") or as numbers (h, m, s).

    >>> time_to_seconds("01:02:03")
    3723
    >>> time_to_seconds(8, 30)
    30600
    """
    hours, minutes, seconds = _time_parts(time, 3)
    return hours * 3600 + minutes * 60 + seconds


def seconds_to_time(seconds: int) -> str:
    """Write a number of seconds as 'hh:mm:ss'.

    >>> seconds_to_time(3723)
    '01:02:03'
    >>> seconds_to_time(90000)
    '25:00:00'
    """
    if seconds < 0:
        raise ValueError(f"seconds_to_time() needs a non-negative number, got {seconds!r}")
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def time_to_minutes(*time) -> int:
    """Convert a time of day to the number of minutes since midnight.

    Give the time as text ("h:m") or as numbers (h, m).

    >>> time_to_minutes("08:30")
    510
    >>> time_to_minutes(13, 5)
    785
    """
    hours, minutes = _time_parts(time, 2)
    return hours * 60 + minutes


def minutes_to_time(minutes: int) -> str:
    """Write a number of minutes as 'hh:mm'.

    >>> minutes_to_time(510)
    '08:30'
    """
    if minutes < 0:
        raise ValueError(f"minutes_to_time() needs a non-negative number, got {minutes!r}")
    hours, mins = divmod(int(minutes), 60)
    return f"{hours:02d}:{mins:02d}"


def is_leap_year(year: int) -> bool:
    """Return True if the year is a leap year (Gregorian calendar).

    >>> is_leap_year(2024)
    True
    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year: int, month: int) -> int:
    """Return how many days a month has, counting leap years.

    >>> days_in_month(2024, 2)
    29
    >>> days_in_month(2026, 4)
    30
    """
    if not 1 <= month <= 12:
        raise ValueError(f"the month must be between 1 and 12, got {month!r}")
    if month == 2:
        return 29 if is_leap_year(year) else 28
    return 30 if month in (4, 6, 9, 11) else 31


def _to_date(value) -> datetime.date:
    """Turn '2024-03-01', '2024.03.01.', (2024, 3, 1) or a date object into a date."""
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        parts = [part for part in re.split(r"\D+", value) if part]
        if len(parts) != 3 or len(parts[0]) != 4:
            raise ValueError(f"write the date year first, like '2024-03-01', got {value!r}")
        value = parts
    parts = list(value)
    if len(parts) != 3:
        raise ValueError(f"a date needs a year, a month and a day, got {value!r}")
    year, month, day = (int(part) for part in parts)
    return datetime.date(year, month, day)


def day_of_year(*date) -> int:
    """Return which day of its year a date is (1 January is day 1).

    Give the date as text ("2024-03-01"), as numbers (2024, 3, 1) or as a
    date object.

    >>> day_of_year(2024, 3, 1)
    61
    >>> day_of_year("2026-12-31")
    365
    """
    d = _to_date(date[0] if len(date) == 1 else date)
    return (d - datetime.date(d.year, 1, 1)).days + 1


def days_between(first, second) -> int:
    """Return how many days there are between two dates (never negative).

    >>> days_between("2024-01-01", "2024-03-01")
    60
    >>> days_between((2026, 12, 25), (2026, 12, 7))
    18
    """
    return abs((_to_date(second) - _to_date(first)).days)


def weekday_name(*date) -> str:
    """Return the English name of the day of the week of a date.

    >>> weekday_name(2026, 12, 7)
    'Monday'
    >>> weekday_name("2000-01-01")
    'Saturday'
    """
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return names[_to_date(date[0] if len(date) == 1 else date).weekday()]


def month_name(month: int) -> str:
    """Return the English name of a month (1 = January).

    >>> month_name(3)
    'March'
    """
    names = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    if not 1 <= month <= 12:
        raise ValueError(f"the month must be between 1 and 12, got {month!r}")
    return names[month - 1]
