"""Coverage needs real assertions, not only execution."""
import pytest

from utils import process


def test_process_doubles_number():
    assert process(21) == 42


def test_process_zero():
    assert process(0) == 0


def test_process_repeats_string():
    assert process("ab") == "abab"


def test_process_rejects_none():
    with pytest.raises(TypeError):
        process(None)
