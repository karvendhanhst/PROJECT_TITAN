from __future__ import annotations

from dataclasses import dataclass

from titan.models.table.financial_table import FinancialTable


@dataclass(frozen=True, slots=True)
class ExtractionResult:
    """
    Result returned by the table extraction pipeline.
    """

    tables: tuple[FinancialTable, ...]

    warnings: tuple[str, ...] = ()