"""Shared fixtures: no import needed in the test files."""
import pytest

from bank import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


@pytest.fixture
def make_account():
    """Factory fixture."""
    def _make(balance=0):
        return BankAccount(balance)
    return _make
