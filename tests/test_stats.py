import pytest

from sandbox.stats import mean


@pytest.mark.parametrize(
    ("values", "result"),
    [([1, 2, 3], 2), ([5], 5), ([1.5, 2.5], 2.0), ([-1, 1], 0)],
)
def test_mean(values, result):
    assert mean(values) == result


def test_mean_rejects_empty():
    with pytest.raises(ValueError, match="values must not be empty"):
        mean([])
