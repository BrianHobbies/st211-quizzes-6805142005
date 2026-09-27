"""
Roman Numeral to Integer Converter
192-211 Automated Software Testing - Week 1

Converts a Roman numeral string (e.g. "XIV") into its integer value (14).
"""

import re

# Map of each basic symbol to its value
SYMBOL_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

# A strict pattern for well-formed Roman numerals from 1 to 3999.
# This rejects malformed input such as "VX", "XXC", "IIII", or "MMMM".
VALID_ROMAN_PATTERN = re.compile(
    r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"
)


def convert(number: str) -> int:
    """
    Convert a Roman numeral string into an integer.

    Args:
        number: A Roman numeral string, e.g. "XIV".

    Returns:
        The integer value of the Roman numeral, e.g. 14.

    Raises:
        ValueError: If `number` is not a valid Roman numeral
            (empty string, contains invalid characters, or uses an
            invalid combination of symbols such as "VX" or "IIII").
        TypeError: If `number` is not a string.
    """
    if not isinstance(number, str):
        raise TypeError(f"Expected a string, got {type(number).__name__}")

    if number == "" or not VALID_ROMAN_PATTERN.match(number):
        raise ValueError(f"Invalid Roman numeral: {number!r}")

    total = 0
    previous_value = 0

    # Walk the numeral from right to left. If a symbol's value is less
    # than the value to its right, it is being used subtractively.
    for symbol in reversed(number):
        value = SYMBOL_VALUES[symbol]
        if value < previous_value:
            total -= value
        else:
            total += value
            previous_value = value

    return total


if __name__ == "__main__":
    # Demo: run the converter on a sample from each input category and
    # print the results, including how invalid input is handled.
    print("Roman Numeral Converter - Demo\n")

    valid_samples = [
        "I", "V", "X", "L", "C", "D", "M",   # single digit
        "II", "III", "XX", "MMM",            # repeated digits
        "VI", "XVI", "LVI",                  # different digits combined
        "IV", "IX", "XL", "XC", "CD", "CM",  # subtractive notation
        "XIX", "XIV", "MCMXCIX",             # digit + subtractive
        "MMMCMXCIX",                         # boundary: largest value
    ]

    print("Valid conversions:")
    for sample in valid_samples:
        result = convert(sample)
        print(f"  {sample:<12} -> {result}")

    invalid_samples = ["", "VX", "XXC", "IIII", "iv"]
    print("\nInvalid input (expected to raise ValueError):")
    for sample in invalid_samples:
        try:
            convert(sample)
        except ValueError as e:
            print(f"  {sample!r:<12} -> ValueError: {e}")
