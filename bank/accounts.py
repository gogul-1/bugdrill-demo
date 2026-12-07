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
        raise ValueError(f"deposit must be positive, got {cents}")
    account.balance += cents
    account.history.append(("deposit", cents))
    return account.balance
