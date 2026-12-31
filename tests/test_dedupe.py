import pytest

from sandbox.dedupe import unique


@pytest.mark.parametrize(
    ("items", "result"),
    [
        (["a", "b", "a", "c", "b"], ["a", "b", "c"]),
        (["a", "b", "c"], ["a", "b", "c"]),
        (["x", "x", "x"], ["x"]),
        ([], []),
    ],
)
def test_unique(items, result):
    assert unique(items) == result


def test_unique_does_not_change_input():
    items = ["a", "b", "a"]
    unique(items)
    assert items == ["a", "b", "a"]
