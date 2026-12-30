import pytest
from duration import parse_duration


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("45s", 45),
        ("10m", 600),
        ("2h", 7200),
        ("1h30m", 5400),
        ("1h1m1s", 3661),
        ("0s", 0),
    ],
)
def test_valid_durations(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize("text", ["", "10", "5x", "30m1h", "-5m", "1h 30m"])
def test_invalid_durations(text):
    with pytest.raises(ValueError, match="invalid duration"):
        parse_duration(text)
