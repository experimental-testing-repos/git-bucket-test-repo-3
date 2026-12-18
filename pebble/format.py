"""Display formatting helpers for Pebble Ledger amounts."""

from decimal import Decimal

from pebble.currency import normalize_currency
from pebble.rounding import Amount, round_amount


def format_money(amount: Amount, currency: str) -> str:
    """Format a monetary amount with two decimal places and currency code."""
    rounded: Decimal = round_amount(amount, places=2)
    code = normalize_currency(currency)
    return f"{rounded:.2f} {code}"
