"""
===========================================================
Project Titan
Heading Detector
===========================================================

Detects whether a line of text represents a financial
statement heading.

Current implementation is intentionally lightweight.

Future versions will support:

- Balance Sheet
- Income Statement
- Cash Flow Statement
- Notes
- Segment Reporting
- OCR-normalized headings

Author: Project Titan
"""

from __future__ import annotations

from dataclasses import dataclass

from .keyword_engine import KeywordEngine


@dataclass(slots=True)
class HeadingDetector:
    """
    Detects financial statement headings.
    """

    keyword_engine: KeywordEngine | None = None

    def __post_init__(self) -> None:
        if self.keyword_engine is None:
            self.keyword_engine = KeywordEngine()

    def detect(self, text: str) -> str | None:
        """
        Detect whether text is a statement heading.

        Returns
        -------
        str | None

        None -> no heading detected
        Heading text -> heading found
        """

        if not text:
            return None

        cleaned = text.strip()

        if cleaned == "":
            return None

        score = self.keyword_engine.score(cleaned)

        if score <= 0.0:
            return None

        return cleaned