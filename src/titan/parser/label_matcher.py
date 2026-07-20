"""
Matches financial statement labels to canonical accounts.
"""

from __future__ import annotations

from titan.domain.account.account import Account
from titan.taxonomy.financial_knowledge_base import FinancialKnowledgeBase


class LabelMatcher:
    """
    Matches raw labels to canonical accounts.
    """

    def __init__(
        self,
        knowledge_base: FinancialKnowledgeBase,
    ) -> None:
        self._knowledge_base = knowledge_base

    def match(
        self,
        label: str,
    ) -> Account | None:
        """
        Match a financial statement label.

        Returns None when no match exists.
        """
        return self._knowledge_base.lookup(label)