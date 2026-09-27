from roman import Roman


def test_roman_to_integer():
    converter = Roman()

    assert converter.convert("III") == 3
    assert converter.convert("IV") == 4
    assert converter.convert("IX") == 9
    assert converter.convert("LVIII") == 58
    assert converter.convert("MCMXCIV") == 1994