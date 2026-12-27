"""pytest.raises."""
import pytest

from calculator import divide


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_by_zero_message():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


def test_zero_divided_by_number_is_allowed():
    assert divide(0, 5) == 0
