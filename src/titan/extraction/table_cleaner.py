"""
===========================================================
Project Titan
Table Cleaner
===========================================================

Utilities for cleaning extracted financial tables.

Features
--------
- Trim whitespace
- Collapse repeated spaces
- Remove note references like "(Note 4)"
- Remove empty rows
- Preserve immutability (returns a new FinancialTable)
"""

from __future__ import annotations

import re

from titan.models.table.financial_cell import FinancialCell
from titan.models.table.financial_row import FinancialRow
from titan.models.table.financial_table import FinancialTable


class TableCleaner:
    """
    Cleans extracted financial tables.
    """

    _NOTE_PATTERN = re.compile(r"\s*\(Note\s+\d+[A-Za-z]?\)", re.IGNORECASE)
    _SPACE_PATTERN = re.compile(r"\s+")

    def clean(self, table: FinancialTable) -> FinancialTable:
        """
        Clean a FinancialTable and return a new instance.
        """

        cleaned_rows: list[FinancialRow] = []

        for row in table.rows:
            cleaned_cells = []

            for cell in row.cells:
                value = self._clean_text(cell.value)

                cleaned_cells.append(
                    FinancialCell(
                        value=value,
                        row=cell.row,
                        column=cell.column,
                    )
                )

            # Skip rows where every cell is empty
            if all(cell.value == "" for cell in cleaned_cells):
                continue

            cleaned_rows.append(
                FinancialRow(cells=tuple(cleaned_cells))
            )

        return FinancialTable(
            page_number=table.page_number,
            rows=tuple(cleaned_rows),
        )

    def _clean_text(self, text: str) -> str:
        """
        Clean a single cell value.
        """

        if not text:
            return ""

        text = text.strip()

        text = self._NOTE_PATTERN.sub("", text)

        text = self._SPACE_PATTERN.sub(" ", text)

        return text.strip()