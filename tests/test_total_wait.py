import pytest

from shipping import total_wait_days


def test_standard_total_wait_includes_packing_and_transit():
    assert total_wait_days(500) == 6


def test_express_total_wait_includes_packing_and_transit():
    assert total_wait_days(500, express=True) == 4


def test_short_distance_still_has_one_transit_day():
    assert total_wait_days(80) == 3


def test_zero_distance_is_an_error():
    with pytest.raises(ValueError):
        total_wait_days(0)
