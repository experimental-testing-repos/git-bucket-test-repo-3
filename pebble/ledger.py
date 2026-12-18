"""Core ledger and entry models for Pebble Ledger."""

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional

from pebble.currency import DEFAULT_CURRENCY, is_supported_currency, normalize_currency
from pebble.rounding import Amount, round_amount


@dataclass(frozen=True)
class Entry:
    account: str
    amount: Decimal
    currency: str
    memo: str = ""


class Ledger:
    """In-memory append-only ledger of monetary entries."""

    def __init__(self, default_currency: Optional[str] = None) -> None:
        self._default_currency = normalize_currency(default_currency or DEFAULT_CURRENCY)
        self._entries: List[Entry] = []

    @property
    def default_currency(self) -> str:
        return self._default_currency

    def record(
        self,
        account: str,
        amount: Amount,
        currency: Optional[str] = None,
        memo: str = "",
    ) -> Entry:
        if not account or not account.strip():
            raise ValueError("Account name must be non-empty")
        code = normalize_currency(currency or self._default_currency)
        if not is_supported_currency(code):
            raise ValueError(f"Unsupported currency: {code}")
        entry = Entry(
            account=account.strip(),
            amount=round_amount(amount, places=2),
            currency=code,
            memo=memo,
        )
        self._entries.append(entry)
        return entry

    def entries_for_account(self, account: str) -> List[Entry]:
        target = account.strip()
        return [e for e in self._entries if e.account == target]

    def accounts(self) -> List[str]:
        return sorted({e.account for e in self._entries})

    def balance(self, account: str, currency: Optional[str] = None) -> Decimal:
        code = normalize_currency(currency or self._default_currency)
        total = Decimal("0.00")
        for entry in self.entries_for_account(account):
            if entry.currency == code:
                total += entry.amount
        return round_amount(total, places=2)

    @property
    def entries(self) -> List[Entry]:
        return list(self._entries)

    def transfer(
        self,
        source: str,
        destination: str,
        amount: Amount,
        currency: Optional[str] = None,
        memo: str = "",
    ) -> None:
        rounded = round_amount(amount, places=2)
        if rounded <= Decimal("0.00"):
            raise ValueError("Transfer amount must be positive")
        self.record(source, -rounded, currency=currency, memo=memo)
        self.record(destination, rounded, currency=currency, memo=memo)
