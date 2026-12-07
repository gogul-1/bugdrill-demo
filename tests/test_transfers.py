from bank.accounts import Account, User, transfer


def test_transfer_moves_money():
    a = Account("a1", "asha", balance=500)
    b = Account("b1", "ben", balance=0)
    transfer(a, b, 200, User("asha"))
    assert a.balance == 300
    assert b.balance == 200


def test_transfer_works_for_admin():
    a = Account("a1", "asha", balance=500)
    b = Account("b1", "ben")
    transfer(a, b, 100, User("root", is_admin=True))
    assert b.balance > 0
