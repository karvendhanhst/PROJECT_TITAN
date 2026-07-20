"""
Project Titan
Financial Cell
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class FinancialCell:
    """
    Represents a single cell in a financial table.
    """

    value: str
    row: int
    column: int