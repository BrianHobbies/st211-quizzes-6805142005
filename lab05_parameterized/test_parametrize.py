"""parametrize, stacking, pytest.param ids and xfail."""
import pytest

from discount import apply_discount
from mathutils import factorial, is_even


@pytest.mark.parametrize("number,expected", [(2, True), (7, False), (0, True), (-3, False)])
def test_is_even(number, expected):
    assert is_even(number) is expected


@pytest.mark.parametrize("n,expected", [(0, 1), (1, 1), (3, 6), (5, 120)])
def test_factorial(n, expected):
    assert factorial(n) == expected


@pytest.mark.parametrize("price,percent,expected", [
    pytest.param(100, 0, 100, id="no_discount"),
    pytest.param(100, 50, 50, id="half_off"),
    pytest.param(100, 100, 0, id="free"),
])
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected


@pytest.mark.parametrize("bad_percent", [-1, 101])
def test_invalid_percent_raises(bad_percent):
    with pytest.raises(ValueError):
        apply_discount(100, bad_percent)


@pytest.mark.parametrize("x", [1, 2, 3])
@pytest.mark.parametrize("y", [10, 20])
def test_cross_product(x, y):
    assert x + y == y + x


@pytest.mark.parametrize("value,expected", [
    pytest.param(3, 9, id="three_squared"),
    pytest.param(5, 20, id="known_bug",
                 marks=pytest.mark.xfail(reason="wrong expected value on purpose")),
])
def test_square(value, expected):
    assert value ** 2 == expected
