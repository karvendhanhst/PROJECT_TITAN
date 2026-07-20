"""
Project Titan
Financial Row
"""

from __future__ import annotations

from dataclasses import dataclass

from .financial_cell import FinancialCell


@dataclass(frozen=True, slots=True)
class FinancialRow:
    """
    Represents one row in a financial table.
    """

    cells: tuple[FinancialCell, ...]