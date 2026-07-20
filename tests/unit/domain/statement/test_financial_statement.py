from decimal import Decimal

from titan.domain.account.account import Account
from titan.domain.line_item.line_item import LineItem
from titan.domain.statement.financial_statement import FinancialStatement
from titan.domain.account.statement_type import StatementType


def test_financial_statement_creation() -> None:

    statement = FinancialStatement(
        statement_type=StatementType.INCOME,
        line_items=(
            LineItem(
                account=Account.REVENUE,
                original_label="Revenue",
                value=Decimal("100"),
            ),
        ),
    )

    assert statement.statement_type is StatementType.INCOME
    assert statement.line_item_count == 1
    assert not statement.is_empty()


def test_empty_statement() -> None:

    statement = FinancialStatement(
        statement_type=StatementType.INCOME,
        line_items=(),
    )

    assert statement.is_empty()
