"""Word helpers."""

import re
from collections import Counter

_WORD = re.compile(r"[a-z]+")


def count_words(text: str) -> dict[str, int]:
    """How often each word occurs in text, in lower case; a word is a run of the letters a to z."""
    return dict(Counter(_WORD.findall(text.lower())))
