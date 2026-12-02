from datetime import date


def _day(value: date) -> str:
    return f"{value:%A}, {value:%B} {value.day}"


def format_date_range(start: date, end: date | None) -> str:
    """e.g. 'Thursday, May 14 to Sunday, May 17'."""
    if end is None or end == start:
        return _day(start)
    return f"{_day(start)} to {_day(end)}"
