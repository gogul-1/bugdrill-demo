import pytest

from bank.accounts import monthly_interest


def test_interest_for_one_month():
    assert monthly_interest(120_000, 6.0) == 600


def test_interest_rounds_down_to_whole_cents():
    assert monthly_interest(1_000, 5.0) == 4


def test_no_interest_on_zero_or_negative_balance():
    assert monthly_interest(0, 5.0) == 0
    assert monthly_interest(-500, 5.0) == 0


def test_zero_rate_earns_nothing():
    assert monthly_interest(10_000, 0.0) == 0


def test_rejects_negative_rate():
    with pytest.raises(ValueError):
        monthly_interest(1_000, -1.0)


def test_one_cent_balance_is_positive_but_earns_nothing():
    assert monthly_interest(1, 5.0) == 0
