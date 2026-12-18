"""Free-form account notes store for Pebble Ledger."""

from typing import Dict, List


class NoteBook:
    """Stores append-only text notes attached to account names."""

    def __init__(self) -> None:
        self._notes: Dict[str, List[str]] = {}

    def add_note(self, account: str, body: str) -> None:
        text = body.strip()
        if not text:
            raise ValueError("Note body must be non-empty")
        self._notes.setdefault(account.strip(), []).append(text)

    def list_notes(self, account: str) -> List[str]:
        return list(self._notes.get(account.strip(), []))
