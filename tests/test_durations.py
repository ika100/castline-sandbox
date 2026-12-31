import pytest

from sandbox.durations import format_duration


@pytest.mark.parametrize(
    ("seconds", "result"),
    [
        (0, "0s"),
        (5, "5s"),
        (60, "1m"),
        (63, "1m 3s"),
        (3600, "1h"),
        (3603, "1h 3s"),
        (3720, "1h 2m"),
        (3723, "1h 2m 3s"),
        (90000, "25h"),
    ],
)
def test_format_duration(seconds, result):
    assert format_duration(seconds) == result


def test_format_duration_rejects_negative():
    with pytest.raises(ValueError, match="seconds must not be negative"):
        format_duration(-1)
