import pytest
from datetime import datetime, timezone, timedelta

# Simple SRS rule test mirroring the API behavior

def next_interval_days(level: int) -> int:
    return 2 ** max(level, 0)

@pytest.mark.parametrize("level,expected", [
    (0, 1), (1, 2), (2, 4), (3, 8)
])
def test_srs_interval(level, expected):
    assert next_interval_days(level) == expected
