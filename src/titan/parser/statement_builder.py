"""
Builds FinancialStatement objects.
"""

from __future__ import annotations

from titan.domain.account.statement_type import StatementType
from titan.domain.line_item.line_item import LineItem
from titan.domain.statement.financial_statement import FinancialStatement


class StatementBuilder:
    """
    Builds immutable FinancialStatement instances.
    """

    def build(
        self,
        statement_type: StatementType,
        line_items: list[LineItem],
    ) -> FinancialStatement:
        return FinancialStatement(
            statement_type=statement_type,
            line_items=tuple(line_items),
        )