"""Expected failures. Expect one XFAIL result."""
import pytest


@pytest.mark.xfail(reason="Float rounding: use approx instead", strict=True)
def test_exact_float_comparison():
    assert 0.1 + 0.2 == 0.3
