"""
Statement parser orchestrator.
"""

from __future__ import annotations

from titan.domain.account.statement_type import StatementType
from titan.domain.statement.financial_statement import FinancialStatement
from titan.parser.label_matcher import LabelMatcher
from titan.parser.numeric_parser import NumericParser
from titan.parser.statement_builder import StatementBuilder


class StatementParser:
    """
    Coordinates parsing of financial tables.
    """

    def __init__(
        self,
        label_matcher: LabelMatcher,
        numeric_parser: NumericParser,
        statement_builder: StatementBuilder,
    ) -> None:
        self._label_matcher = label_matcher
        self._numeric_parser = numeric_parser
        self._statement_builder = statement_builder

    def parse(
        self,
        statement_type: StatementType,
    ) -> FinancialStatement:
        """
        Placeholder implementation.

        Full FinancialTable parsing will be implemented
        after the ingestion layer is complete.
        """

        return self._statement_builder.build(
            statement_type,
            [],
        )