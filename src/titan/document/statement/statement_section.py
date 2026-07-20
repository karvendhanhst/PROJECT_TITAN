from __future__ import annotations

from dataclasses import dataclass

from titan.models.pdf import PDFPage
from titan.models.statement.statement_location import StatementLocation


@dataclass(frozen=True, slots=True)
class StatementSection:
    """
    A detected financial statement.
    """

    location: StatementLocation

    pages: tuple[PDFPage, ...]