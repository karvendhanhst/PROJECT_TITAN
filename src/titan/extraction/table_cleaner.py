"""
Project Titan - Financial Table Cleaner.

Cleans extracted financial tables by removing extraction artefacts while
preserving the financial meaning of the data.

This module NEVER:
- Parses numeric values
- Maps financial accounts
- Changes table structure
- Performs financial validation
"""

from __future__ import annotations

import logging
import re

from titan.models.table.financial_cell import FinancialCell
from titan.models.table.financial_row import FinancialRow
from titan.models.table.financial_table import FinancialTable

logger = logging.getLogger(__name__)


class TableCleaner:
    """
    Cleans FinancialTable objects.

    Responsibilities
    ----------------
    - Trim whitespace
    - Collapse repeated whitespace
    - Remove note references
    - Remove empty rows
    """

    _MULTISPACE_PATTERN = re.compile(r"\s+")
    _NOTE_PATTERN = re.compile(
        r"\s*\((?:note\s*)?\d+[a-zA-Z]?\)",
        re.IGNORECASE,
    )

    def clean(
        self,
        table: FinancialTable,
    ) -> FinancialTable:
        """
        Return a cleaned copy of the financial table.

        Parameters
        ----------
        table:
            Financial table to clean.

        Returns
        -------
        FinancialTable
            New cleaned table.
        """

        logger.debug(
            "Cleaning table from page %s",
            table.page_number,
        )

        cleaned_rows: list[FinancialRow] = []

        for row in table.rows:

            cleaned_row = self._clean_row(row)

            if self._is_empty_row(cleaned_row):
                continue

            cleaned_rows.append(cleaned_row)

        logger.debug(
            "Finished cleaning table. Original rows=%d Cleaned rows=%d",
            len(table.rows),
            len(cleaned_rows),
        )

        return FinancialTable(
            page_number=table.page_number,
            rows=tuple(cleaned_rows),
        )

    def _clean_row(
        self,
        row: FinancialRow,
    ) -> FinancialRow:

        cleaned_cells = tuple(
            self._clean_cell(cell)
            for cell in row.cells
        )

        return FinancialRow(cells=cleaned_cells)

    def _clean_cell(
        self,
        cell: FinancialCell,
    ) -> FinancialCell:

        cleaned_value = self._clean_text(cell.value)

        return FinancialCell(
            value=cleaned_value,
            row=cell.row,
            column=cell.column,
        )

    def _clean_text(
        self,
        text: str,
    ) -> str:

        text = text.strip()

        text = self._NOTE_PATTERN.sub("", text)

        text = self._MULTISPACE_PATTERN.sub(" ", text)

        return text.strip()

    @staticmethod
    def _is_empty_row(
        row: FinancialRow,
    ) -> bool:

        return all(
            cell.value == ""
            for cell in row.cells
        )