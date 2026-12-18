"""CSV export helper for Pebble Ledger."""

import csv
import io
from typing import Iterable

from pebble.ledger import Entry


def entries_to_csv(entries: Iterable[Entry]) -> str:
    """Serialize ledger entries to a CSV string with a header row."""
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["account", "amount", "currency", "memo"])
    for entry in entries:
        writer.writerow([entry.account, str(entry.amount), entry.currency, entry.memo])
    return buffer.getvalue()
