"""Simple monthly budget cap helper for Pebble Ledger."""

from decimal import Decimal
from typing import Dict

from pebble.rounding import Amount, round_amount


class BudgetTracker:
    """Tracks spending caps per category."""

    def __init__(self) -> None:
        self._caps: Dict[str, Decimal] = {}

    def set_cap(self, category: str, cap: Amount) -> None:
        amount = round_amount(cap, places=2)
        if amount < Decimal("0.00"):
            raise ValueError("Budget cap cannot be negative")
        self._caps[category.strip()] = amount

    def remaining(self, category: str, spent: Amount) -> Decimal:
        cap = self._caps.get(category.strip(), Decimal("0.00"))
        return round_amount(cap - round_amount(spent, places=2), places=2)
