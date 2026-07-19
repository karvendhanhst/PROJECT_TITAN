from __future__ import annotations

from dataclasses import dataclass

from titan.models.table.financial_cell import FinancialCell


@dataclass(frozen=True, slots=True)
class FinancialRow:
    """
    Represents one row of a financial table.
    """

    cells: tuple[FinancialCell, ...]

    @property
    def label(self) -> str:
        return self.cells[0].value if self.cells else ""