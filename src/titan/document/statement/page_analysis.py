from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PageAnalysis:
    """
    Result of analyzing a single PDF page.
    """

    page_number: int

    heading: str | None

    keyword_score: float

    table_score: float

    statement_probability: float