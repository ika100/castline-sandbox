"""List helpers."""

from typing import Any


def chunked(items: list[Any], size: int) -> list[list[Any]]:
    """`items` split in order into lists of `size` items; the last may be shorter."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i : i + size] for i in range(0, len(items), size)]
