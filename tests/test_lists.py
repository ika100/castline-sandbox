import pytest

from sandbox.lists import chunked


@pytest.mark.parametrize(
    ("items", "size", "result"),
    [
        ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]),
        ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
        ([1, 2], 5, [[1, 2]]),
        ([1, 2, 3], 1, [[1], [2], [3]]),
        ([], 3, []),
    ],
)
def test_chunked(items, size, result):
    assert chunked(items, size) == result


@pytest.mark.parametrize("size", [0, -1])
def test_chunked_rejects_small_size(size):
    with pytest.raises(ValueError, match="size must be at least 1"):
        chunked([1], size)
