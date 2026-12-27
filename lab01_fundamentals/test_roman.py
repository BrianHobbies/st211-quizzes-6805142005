"""
Pytest tests for roman.convert()
192-211 Automated Software Testing - Week 1

Tests are organized by the input categories identified in the lecture:
  - Single digit
  - Multiple (repeated) digits
  - Different digits added together
  - Subtractive notation
  - Digit + subtractive notation combined
  - Boundary cases
  - Invalid input
"""

import pytest

from roman import convert


# ---------------------------------------------------------------------
# Category: Single digit
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("I", 1),
        ("V", 5),
        ("X", 10),
        ("L", 50),
        ("C", 100),
        ("D", 500),
        ("M", 1000),
    ],
)
def test_single_digit(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Multiple (repeated) digits
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("II", 2),
        ("III", 3),
        ("XX", 20),
        ("XXX", 30),
        ("CC", 200),
        ("MMM", 3000),
    ],
)
def test_repeated_digits(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Different digits added together
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("VI", 6),
        ("XVI", 16),
        ("LVI", 56),
        ("CLXVI", 166),
        ("MDCLXVI", 1666),
    ],
)
def test_different_digits_combined(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Subtractive notation
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("IV", 4),
        ("IX", 9),
        ("XL", 40),
        ("XC", 90),
        ("CD", 400),
        ("CM", 900),
    ],
)
def test_subtractive_notation(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Digit + subtractive notation combined
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("XIX", 19),
        ("XIV", 14),
        ("XXIV", 24),
        ("CXCIX", 199),
        ("MCMXCIX", 1999),
        ("MMXXIV", 2024),
    ],
)
def test_digit_plus_subtractive(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Boundary cases
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("I", 1),              # smallest valid value
        ("MMMCMXCIX", 3999),   # largest standard value
        ("III", 3),            # max legal repetition of I
        ("XXX", 30),           # max legal repetition of X
        ("CCC", 300),          # max legal repetition of C
        ("MMM", 3000),         # max legal repetition of M
    ],
)
def test_boundaries(numeral, expected):
    assert convert(numeral) == expected


# ---------------------------------------------------------------------
# Category: Invalid input
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "numeral",
    [
        "",          # empty string
        "VX",        # invalid subtractive pairing
        "XXC",       # invalid subtractive pairing
        "IIII",      # too many repeated I's (should be IV)
        "VV",        # V cannot repeat
        "LL",        # L cannot repeat
        "DD",        # D cannot repeat
        "IL",        # invalid subtraction (skips symbols)
        "IC",        # invalid subtraction (skips symbols)
        "MMMM",      # too many repeated M's (exceeds 3999 range)
        "ABC",       # not Roman symbols at all
        "iv",        # lowercase not accepted
        "1V",        # mixed numeral and digit
        "X I",       # whitespace in the middle
    ],
)
def test_invalid_input_raises_value_error(numeral):
    with pytest.raises(ValueError):
        convert(numeral)


@pytest.mark.parametrize("numeral, expected", [("LVIII", 58), ("MCMXCIV", 1994)])
def test_larger_examples(numeral, expected):
    assert convert(numeral) == expected


def test_non_string_input_raises_type_error():
    with pytest.raises(TypeError):
        convert(42)


if __name__ == "__main__":
    # Running this file directly (e.g. `python test_roman.py`) executes
    # the whole suite via pytest and prints verbose pass/fail results,
    # so you don't have to remember to type `pytest -v` yourself.
    raise SystemExit(pytest.main([__file__, "-v"]))
