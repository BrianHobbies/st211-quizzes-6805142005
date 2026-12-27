"""conftest.py fixtures and factory fixtures."""


def test_deposit(account):
    account.deposit(50)
    assert account.balance == 150


def test_each_test_gets_fresh_account(account):
    assert account.balance == 100


def test_factory_builds_independent_accounts(make_account):
    a, b = make_account(100), make_account(200)
    a.withdraw(100)
    assert (a.balance, b.balance) == (0, 200)


def test_factory_default_balance(make_account):
    assert make_account().balance == 0
