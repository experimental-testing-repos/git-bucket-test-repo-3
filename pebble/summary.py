"""Per-account balance summary helpers for Pebble Ledger."""

from decimal import Decimal
from typing import Dict, Optional

from pebble.ledger import Ledger


def account_balances(ledger: Ledger, currency: Optional[str] = None) -> Dict[str, Decimal]:
    """Return a mapping of each known account to its balance in the given currency."""
    return {account: ledger.balance(account, currency=currency) for account in ledger.accounts()}
