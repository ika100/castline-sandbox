import pytest

from sandbox.lines import count_lines


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", 0),
        ("hello", 1),
        ("one\ntwo\nthree", 3),
        ("one\ntwo\n", 2),
        ("one\n\ntwo", 2),
        ("\n\n\n", 0),
        ("a\r\nb\r\n", 2),
    ],
)
def test_count_lines(text, expected):
    assert count_lines(text) == expected
