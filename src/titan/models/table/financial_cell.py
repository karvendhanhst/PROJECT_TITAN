from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class FinancialCell:
    """
    Represents a single table cell.
    """

    value: str
    row: int
    column: int