"""Closes every line and branch gap in shipping.py."""
import pytest

from shipping import calculate_shipping, free_shipping_eligible


def test_basic_shipping():
    assert calculate_shipping(10) == 20


def test_express_shipping():
    assert calculate_shipping(10, express=True) == 30


@pytest.mark.parametrize("weight", [0, -5])
def test_non_positive_weight_raises(weight):
    with pytest.raises(ValueError):
        calculate_shipping(weight)


def test_heavy_surcharge_boundary():
    assert calculate_shipping(100) == 200
    assert calculate_shipping(101) == 252


def test_free_shipping_boundary():
    assert free_shipping_eligible(999) is False
    assert free_shipping_eligible(1000) is True
