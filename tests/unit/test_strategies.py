import pytest

from app.strategies.twap import generate_twap_schedule


def test_twap_even_split():
    assert generate_twap_schedule(100, 4) == [25, 25, 25, 25]


def test_twap_remainder_distributed():
    schedule = generate_twap_schedule(10, 3)
    assert schedule == [4, 3, 3]
    assert sum(schedule) == 10


def test_twap_invalid_inputs():
    with pytest.raises(ValueError):
        generate_twap_schedule(0, 5)
    with pytest.raises(ValueError):
        generate_twap_schedule(100, 0)
