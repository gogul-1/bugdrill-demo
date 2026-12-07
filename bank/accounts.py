from dataclasses import dataclass, field


class NotAllowed(Exception):
    pass


@dataclass
class User:
    name: str
    is_admin: bool = False


@dataclass
class Account:
    id: str
    owner: str
    balance: int = 0  # cents
    history: list[tuple[str, int]] = field(default_factory=list)


def deposit(account: Account, cents: int) -> int:
    if cents <= 0:
        raise ValueError("deposit must be positive")
    account.balance += cents
    account.history.append(("deposit", cents))
    return account.balance


def monthly_interest(balance_cents: int, annual_rate_percent: float) -> int:
    """Interest for one month, in whole cents, rounded down. Negative balances earn nothing."""
    if annual_rate_percent < 0:
        raise ValueError("rate can't be negative")
    if balance_cents <= 0:
        return 0
    return int(balance_cents * annual_rate_percent / 100 / 12)
