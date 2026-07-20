"""
Core table cell model.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Cell:
    """
    Represents a single cell extracted from any data source.
    """

    row_index: int
    column_index: int
    text: str

    @property
    def is_empty(self) -> bool:
        """Return True if the cell contains only whitespace."""
        return self.text.strip() == ""

    @property
    def normalized_text(self) -> str:
        """Return trimmed text."""
        return self.text.strip()