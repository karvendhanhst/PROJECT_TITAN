"""
Financial statement aggregate.
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.domain.line_item.line_item import LineItem
from titan.domain.account.statement_type import StatementType


@dataclass(frozen=True, slots=True)
class FinancialStatement:
    """
    Represents a complete financial statement.
    """

    statement_type: StatementType
    line_items: tuple[LineItem, ...]

    @property
    def line_item_count(self) -> int:
        return len(self.line_items)

    def is_empty(self) -> bool:
        return not self.line_items