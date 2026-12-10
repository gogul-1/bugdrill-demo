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


DAILY_LIMIT = 1_000_000  # cents


def transfer(source: Account, target: Account, cents: int, actor: User, sent_today: int = 0) -> None:
    """Move money between accounts. Only the owner of the source account (or an admin) may do it,
    never more than the balance, and never above the daily limit."""
    if actor.name != source.owner and not actor.is_admin:
        raise NotAllowed("only the account owner can send money")
    if cents <= 0:
        raise ValueError("amount must be positive")
    if cents > source.balance:
        raise ValueError("insufficient funds")
    if sent_today + cents > DAILY_LIMIT:
        raise ValueError("daily limit exceeded")
    source.balance -= cents
    target.balance += cents
    source.history.append(("transfer_out", cents))
    target.history.append(("transfer_in", cents))
