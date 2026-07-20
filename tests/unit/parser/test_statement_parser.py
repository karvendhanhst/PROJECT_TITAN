from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account import Account
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.parser.label_matcher import LabelMatcher
from titan.parser.numeric_parser import NumericParser
from titan.parser.statement_builder import StatementBuilder
from titan.parser.statement_parser import StatementParser
from titan.taxonomy.financial_knowledge_base import FinancialKnowledgeBase


def make_definition() -> AccountDefinition:
    return AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=("Sales",),
    )


def test_empty_statement() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    parser = StatementParser(
        label_matcher=LabelMatcher(kb),
        numeric_parser=NumericParser(),
        statement_builder=StatementBuilder(),
    )

    statement = parser.parse(StatementType.INCOME)

    assert statement.statement_type is StatementType.INCOME
    assert statement.is_empty()