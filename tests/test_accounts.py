import pytest

from bank.accounts import Account, deposit


def test_deposit_adds_to_balance():
    acc = Account("a1", "asha", balance=100)
    assert deposit(acc, 50) == 150
    assert acc.history == [("deposit", 50)]


def test_deposit_rejects_zero():
    with pytest.raises(ValueError):
        deposit(Account("a1", "asha"), 0)


def test_deposit_rejects_negative():
    with pytest.raises(ValueError):
        deposit(Account("a1", "asha"), -5)
