"""Deduplication helpers."""


def unique(items: list[str]) -> list[str]:
    """`items` without duplicates, in the order of their first appearance."""
    return list(dict.fromkeys(items))
