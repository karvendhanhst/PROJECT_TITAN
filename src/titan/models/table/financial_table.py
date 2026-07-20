"""
Project Titan
Financial Table
"""

from __future__ import annotations

from dataclasses import dataclass

from .financial_row import FinancialRow


@dataclass(frozen=True, slots=True)
class FinancialTable:
    """
    Represents an extracted financial table.
    """

    page_number: int
    rows: tuple[FinancialRow, ...]