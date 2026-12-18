"""Entry filtering helpers for Pebble Ledger."""

from decimal import Decimal
from typing import Iterable, List

from pebble.ledger import Entry


def filter_by_min_amount(entries: Iterable[Entry], minimum: Decimal) -> List[Entry]:
    """Return entries whose amount is greater than or equal to minimum."""
    return [entry for entry in entries if entry.amount >= minimum]


def filter_by_memo_prefix(entries: Iterable[Entry], prefix: str) -> List[Entry]:
    """Return entries whose memo starts with the given prefix."""
    return [entry for entry in entries if entry.memo.startswith(prefix)]
