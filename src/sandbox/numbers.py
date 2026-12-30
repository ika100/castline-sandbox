"""Number helpers."""


def clamp(value: float, low: float, high: float) -> float:
    """`value` limited to the range from `low` to `high`, both ends included."""
    if low > high:
        raise ValueError("low must not be greater than high")
    return max(low, min(value, high))
