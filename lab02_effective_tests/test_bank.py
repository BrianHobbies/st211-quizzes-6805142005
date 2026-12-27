"""AAA, one behaviour per test, independent tests, descriptive names."""
import pytest

from bank import BankAccount


def test_deposit_positive_amount_increases_balance():
    account = BankAccount(100)
    new_balance = account.deposit(50)
    assert new_balance == 150


def test_deposit_zero_raises_value_error():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.deposit(0)


def test_withdraw_exact_balance_leaves_zero():
    account = BankAccount(100)
    account.withdraw(100)
    assert account.balance == 0


def test_withdraw_more_than_balance_keeps_balance_unchanged():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.balance == 100
