# tests/unit/domain/account/test_statement_type.py

from titan.domain.account.statement_type import StatementType


def test_income_statement():
    assert StatementType.INCOME.value == "income"


def test_balance_sheet():
    assert StatementType.BALANCE_SHEET.value == "balance_sheet"


def test_display_name():
    assert StatementType.INCOME.display_name == "Income Statement"