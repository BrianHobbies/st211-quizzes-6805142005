"""Shared state, the problem shown in Lab 2.

Passes when the whole file runs in order, but test_b_withdraw fails on its own.
"""
from bank import BankAccount

shared_account = BankAccount(100)


def test_a_deposit():
    shared_account.deposit(50)
    assert shared_account.balance == 150


def test_b_withdraw():
    shared_account.withdraw(30)
    assert shared_account.balance == 120
