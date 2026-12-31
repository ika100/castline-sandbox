"""Slug helpers."""

import re


def slugify(text: str) -> str:
    """Lower-case text with runs of other characters as one hyphen, none at the ends."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
