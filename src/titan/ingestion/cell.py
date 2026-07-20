"""
Raw extracted cell.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Cell:
    """
    Represents one extracted table cell.
    """

    row: int
    column: int
    text: str

    @property
    def is_empty(self) -> bool:
        return self.text.strip() == ""