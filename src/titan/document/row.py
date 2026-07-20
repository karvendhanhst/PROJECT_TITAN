"""
Core table row model.
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.models.cell import Cell


@dataclass(frozen=True, slots=True)
class Row:
    """
    Represents a single row in a table.
    """

    index: int
    cells: tuple[Cell, ...]

    @property
    def is_empty(self) -> bool:
        """
        Return True if all cells are empty.
        """
        return all(cell.is_empty for cell in self.cells)

    @property
    def cell_count(self) -> int:
        """
        Number of cells in the row.
        """
        return len(self.cells)

    def cell(self, column_index: int) -> Cell:
        """
        Return a cell by column index.
        """
        return self.cells[column_index]