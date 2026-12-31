import pytest

from sandbox.words import count_words


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", {}),
        ("hello", {"hello": 1}),
        ("the cat the hat", {"the": 2, "cat": 1, "hat": 1}),
        ("Hello HELLO hello", {"hello": 3}),
        ("well, well: done!", {"well": 2, "done": 1}),
        ("don't", {"don": 1, "t": 1}),
        ("abc123def", {"abc": 1, "def": 1}),
        ("123 !!! ???", {}),
    ],
)
def test_count_words(text, expected):
    assert count_words(text) == expected
