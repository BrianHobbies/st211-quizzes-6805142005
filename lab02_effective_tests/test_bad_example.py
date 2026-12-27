from bank import BankAccount


# Example of what to avoid: several actions in one test.
def test_deposit_increases_balance():
    account = BankAccount(balance = 100)
    account.deposit(50)
    account.withdraw(30)
    account.deposit(10)
    assert account.balance == 130