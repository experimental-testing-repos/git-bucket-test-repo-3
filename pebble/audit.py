"""Lightweight audit trail formatting for Pebble Ledger."""

from typing import List

from pebble.ledger import Ledger


def format_audit_log(ledger: Ledger) -> List[str]:
    """Return human-readable audit lines for every entry in insertion order."""
    lines: List[str] = []
    for index, entry in enumerate(ledger.entries, start=1):
        memo_part = f" ({entry.memo})" if entry.memo else ""
        lines.append(f"#{index} {entry.account}: {entry.amount} {entry.currency}{memo_part}")
    return lines
