"""
===========================================================
Project Titan
Keyword Engine
===========================================================

Scores text using financial statement keywords.

Future versions may support:

- Fuzzy matching
- NLP
- Embeddings
- OCR correction
- Language detection

Author: Project Titan
"""

from __future__ import annotations


class KeywordEngine:
    """
    Scores text based on known financial statement keywords.
    """

    DEFAULT_KEYWORDS = {
        "balance sheet",
        "statement of financial position",
        "income statement",
        "profit and loss",
        "statement of profit and loss",
        "cash flow statement",
        "statement of cash flows",
        "notes",
        "assets",
        "liabilities",
        "equity",
        "revenue",
        "expenses",
    }

    def __init__(self, keywords: set[str] | None = None) -> None:
        self._keywords = (
            {k.lower() for k in keywords}
            if keywords
            else self.DEFAULT_KEYWORDS
        )

    @property
    def keywords(self) -> set[str]:
        return self._keywords

    def score(self, text: str) -> float:
        """
        Calculate a keyword score.

        Returns
        -------
        float

        0.0 -> no match

        1.0 -> exact keyword

        0.5 -> partial keyword
        """

        if not text:
            return 0.0

        cleaned = text.strip().lower()

        if cleaned == "":
            return 0.0

        if cleaned in self._keywords:
            return 1.0

        for keyword in self._keywords:
            if keyword in cleaned:
                return 0.5

        return 0.0