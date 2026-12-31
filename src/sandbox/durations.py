"""Duration helpers."""


def format_duration(seconds: int) -> str:
    """`seconds` as hours, minutes and seconds ("1h 2m 3s"), leaving out zero parts."""
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    parts = [
        f"{value}{unit}" for value, unit in ((hours, "h"), (minutes, "m"), (secs, "s")) if value
    ]
    return " ".join(parts) or "0s"
