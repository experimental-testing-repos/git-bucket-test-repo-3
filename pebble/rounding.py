"""Deterministic decimal rounding helpers for Pebble Ledger."""

from decimal import Decimal, ROUND_HALF_UP
from typing import Union

Amount = Union[int, float, str, Decimal]


def to_decimal(value: Amount) -> Decimal:
    """Convert a numeric value to Decimal using string representation."""
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


def round_amount(value: Amount, places: int = 2) -> Decimal:
    """Round a monetary amount using half-up semantics."""
    if places < 0:
        raise ValueError("places must be non-negative")
    quantum = Decimal(10) ** (-places)
    return to_decimal(value).quantize(quantum, rounding=ROUND_HALF_UP)


def round_cents(value: Amount) -> int:
    """Round an amount to the nearest integer cent."""
    rounded = round_amount(value, places=2)
    return int((rounded * 100).to_integral_value(rounding=ROUND_HALF_UP))
