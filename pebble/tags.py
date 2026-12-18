"""Simple tag registry for categorizing Pebble Ledger accounts."""

from typing import Dict, List, Set


class TagRegistry:
    """Maps account names to sets of normalized lowercase tags."""

    def __init__(self) -> None:
        self._tags: Dict[str, Set[str]] = {}

    def add(self, account: str, tag: str) -> None:
        cleaned = tag.strip().lower()
        if not cleaned:
            raise ValueError("Tag must be non-empty")
        self._tags.setdefault(account.strip(), set()).add(cleaned)

    def tags_for(self, account: str) -> List[str]:
        return sorted(self._tags.get(account.strip(), set()))
