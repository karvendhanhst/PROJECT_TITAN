"""
===========================================================
Project Titan - Keyword Engine
===========================================================

Scores the likelihood that a page belongs to a financial
statement using keyword frequency.
"""

from __future__ import annotations

import re
from collections import Counter


class KeywordEngine:
    """Compute a normalized financial keyword score."""

    _WORD_PATTERN = re.compile(r"[A-Za-z]+")

    KEYWORDS = frozenset({
        "revenue",
        "sales",
        "income",
        "profit",
        "loss",
        "expenses",
        "asset",
        "assets",
        "liability",
        "liabilities",
        "equity",
        "cash",
        "financial",
        "statement",
        "balance",
        "operating",
        "finance",
        "shareholders",
        "borrowings",
        "inventory",
        "receivable",
        "payable",
        "depreciation",
        "amortization",
        "tax",
        "earnings",
        "ebit",
        "ebitda",
        "dividend",
    })

    def score(self, text: str) -> float:
        """
        Compute keyword score.

        Returns
        -------
        float
            Value between 0.0 and 1.0.
        """

        if not text.strip():
            return 0.0

        words = self._WORD_PATTERN.findall(text.lower())

        if not words:
            return 0.0

        counts = Counter(words)

        keyword_hits = sum(
            counts[word]
            for word in self.KEYWORDS
            if word in counts
        )

        score = keyword_hits / len(words)

        return min(score, 1.0)