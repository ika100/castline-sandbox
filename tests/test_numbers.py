import pytest

from sandbox.numbers import clamp


@pytest.mark.parametrize(
    ("value", "result"),
    [(5, 5), (-1, 0), (11, 10), (0, 0), (10, 10), (2.5, 2.5)],
)
def test_clamp(value, result):
    assert clamp(value, 0, 10) == result


def test_clamp_equal_bounds():
    assert clamp(7, 3, 3) == 3


def test_clamp_rejects_low_above_high():
    with pytest.raises(ValueError, match="low must not be greater than high"):
        clamp(1, 10, 0)
