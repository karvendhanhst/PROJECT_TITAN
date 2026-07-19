from __future__ import annotations

from dataclasses import dataclass

from titan.models.statement.statement_type import StatementType


@dataclass(frozen=True, slots=True)
class StatementLocation:
    """
    Location of a financial statement inside an annual report.
    """

    statement_type: StatementType

    start_page: int

    end_page: int

    confidence: float