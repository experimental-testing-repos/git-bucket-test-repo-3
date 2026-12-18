"""Currency definitions and normalization helpers for Pebble Ledger."""

DEFAULT_CURRENCY = "USD"

SUPPORTED_CURRENCIES = frozenset({"USD", "EUR", "GBP", "JPY", "CAD"})


def normalize_currency(code: str) -> str:
    """Return a trimmed, uppercase ISO-like currency code."""
    if not code or not code.strip():
        raise ValueError("Currency code must be non-empty")
    return code.strip().upper()


def is_supported_currency(code: str) -> bool:
    """Check whether a currency code is supported (case-insensitive)."""
    try:
        return normalize_currency(code) in SUPPORTED_CURRENCIES
    except ValueError:
        return False
