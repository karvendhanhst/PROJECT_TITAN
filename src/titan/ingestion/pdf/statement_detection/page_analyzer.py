"""
===========================================================
Project Titan - Page Analyzer
===========================================================

Analyzes PDF pages and extracts features used by the
statement detection engine.
"""

from __future__ import annotations

from titan.ingestion.statement_detection.heading_detector import (
    HeadingDetector,
)
from titan.ingestion.statement_detection.keyword_engine import (
    KeywordEngine,
)
from titan.models.pdf import PDFDocument
from titan.models.statement.page_analysis import PageAnalysis


class PageAnalyzer:
    """
    Analyze PDF pages.
    """

    def __init__(
        self,
        heading_detector: HeadingDetector | None = None,
        keyword_engine: KeywordEngine | None = None,
    ) -> None:
        self._heading_detector = (
            heading_detector or HeadingDetector()
        )

        self._keyword_engine = (
            keyword_engine or KeywordEngine()
        )

    def analyze(
        self,
        document: PDFDocument,
    ) -> list[PageAnalysis]:
        """
        Analyze every page in the document.
        """

        analyses: list[PageAnalysis] = []

        for page in document.pages:

            heading = self._heading_detector.detect(
                page.text
            )

            keyword_score = self._keyword_engine.score(
                page.text
            )

            table_score = self._table_score(
                page.text
            )

            probability = self._probability(
                keyword_score,
                table_score,
                heading,
            )

            analyses.append(
                PageAnalysis(
                    page_number=page.page_number,
                    heading=heading,
                    keyword_score=keyword_score,
                    table_score=table_score,
                    statement_probability=probability,
                )
            )

        return analyses

    def _table_score(self, text: str) -> float:
        """
        Estimate table density.
        """

        lines = text.splitlines()

        if not lines:
            return 0.0

        numeric_lines = 0

        for line in lines:

            digits = sum(c.isdigit() for c in line)

            if digits >= 8:
                numeric_lines += 1

        return numeric_lines / len(lines)

    def _probability(
        self,
        keyword_score: float,
        table_score: float,
        heading: str | None,
    ) -> float:
        """
        Combine heuristics into a probability.
        """

        heading_bonus = 0.2 if heading else 0.0

        probability = (
            keyword_score * 0.45
            + table_score * 0.35
            + heading_bonus
        )

        return min(probability, 1.0)