from __future__ import annotations

from dataclasses import dataclass

from titan.models.table.financial_row import FinancialRow


@dataclass(frozen=True, slots=True)
class FinancialTable:
    """
    Financial table extracted from a statement.
    """

    page_number: int

    rows: tuple[FinancialRow, ...]