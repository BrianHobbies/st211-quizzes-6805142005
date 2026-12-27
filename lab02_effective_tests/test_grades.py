"""Boundary value analysis."""
import pytest

from grades import letter_grade


def test_each_threshold_gets_higher_grade():
    assert letter_grade(80) == "A"
    assert letter_grade(70) == "B"
    assert letter_grade(60) == "C"


def test_just_below_each_threshold_gets_lower_grade():
    assert letter_grade(79) == "B"
    assert letter_grade(69) == "C"
    assert letter_grade(59) == "F"


def test_minimum_and_maximum_are_valid():
    assert letter_grade(0) == "F"
    assert letter_grade(100) == "A"


def test_just_outside_range_raises():
    with pytest.raises(ValueError):
        letter_grade(-1)
    with pytest.raises(ValueError):
        letter_grade(101)
