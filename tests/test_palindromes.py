import pytest

from sandbox.palindromes import is_palindrome


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("racecar", True),
        ("A man, a plan, a canal: Panama", True),
        ("12321", True),
        ("Was it a car or a cat I saw?", True),
        ("hello", False),
        ("12345", False),
        ("ab", False),
        ("a", True),
        ("", True),
        ("!!! ???", True),
    ],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected
