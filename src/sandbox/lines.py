"""Line helpers."""


def count_lines(text: str) -> int:
    """How many lines of text are not empty; an empty text gives 0."""
    return sum(1 for line in text.splitlines() if line)
