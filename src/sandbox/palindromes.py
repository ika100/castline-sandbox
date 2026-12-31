"""Palindrome helpers."""


def is_palindrome(text: str) -> bool:
    """True when the letters and digits of text read the same both ways, ignoring case."""
    kept = [c.lower() for c in text if c.isalnum()]
    return kept == kept[::-1]
