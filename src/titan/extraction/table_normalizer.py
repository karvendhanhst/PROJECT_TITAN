"""
Project Titan - Financial Table Normalizer.

Normalizes extracted financial tables while preserving their financial meaning.
"""

from __future__ import annotations

import logging
import re
import unicodedata

from titan.models.table.financial_cell import FinancialCell
from titan.models.table.financial_row import FinancialRow
from titan.models.table.financial_table import FinancialTable

logger = logging.getLogger(__name__)


class TableNormalizer:
    """
    Normalizes textual content within financial tables.
    """

    _MULTISPACE = re.compile(r"\s+")
    _DASHES = re.compile(r"[‐-‒–—−]")
    _NUMERIC = re.compile(r"^[\d,().\-+%₹$€£]+$")

    def process(
        self,
        table: FinancialTable,
    ) -> FinancialTable:
        """
        Normalize every cell in the table.
        """

        logger.debug(
            "Normalizing table (page=%s)",
            table.page_number,
        )

        rows = tuple(
            self._normalize_row(row)
            for row in table.rows
        )

        return FinancialTable(
            page_number=table.page_number,
            rows=rows,
        )

    def _normalize_row(
        self,
        row: FinancialRow,
    ) -> FinancialRow:

        return FinancialRow(
            cells=tuple(
                self._normalize_cell(cell)
                for cell in row.cells
            )
        )

    def _normalize_cell(
        self,
        cell: FinancialCell,
    ) -> FinancialCell:

        value = cell.value

        if self._is_numeric(value):
            normalized = value
        else:
            normalized = self._normalize_text(value)

        return FinancialCell(
            value=normalized,
            row=cell.row,
            column=cell.column,
        )

    def _normalize_text(
        self,
        text: str,
    ) -> str:
        """
        Normalize textual labels.
        """

        text = unicodedata.normalize("NFKC", text)

        text = self._DASHES.sub("-", text)

        text = (
            text
            .replace("“", '"')
            .replace("”", '"')
            .replace("‘", "'")
            .replace("’", "'")
        )

        text = self._MULTISPACE.sub(" ", text)

        text = text.strip()

        if text.isupper():
            text = text.title()

        return text

    def _is_numeric(
        self,
        value: str,
    ) -> bool:
        """
        Returns True if the cell appears numeric.
        """

        return bool(self._NUMERIC.fullmatch(value.strip())) 