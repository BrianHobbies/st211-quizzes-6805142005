from bank import BankAccount

def test_depoist_indenpendent():
    account = BankAccount(100)
    account.deposit(50)
    assert account.balance == 150 

def test_withdraw_indenpendent():
    account = BankAccount(100)
    account.withdraw(50)
    assert account.balance == 50