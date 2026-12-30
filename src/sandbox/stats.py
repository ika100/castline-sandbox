"""Statistics helpers."""


def mean(values: list[float]) -> float:
    """The arithmetic mean of `values`."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
